from abc import ABC, abstractmethod
from contextlib import contextmanager
from datetime import datetime, timezone
from exception import *
from util.connection import DBConnection
from dao.activity import ActivityLog
from dao.rules import text, number, slot, reservation_rules, invoice, transition
from dao.reports import REPORTS
from entity import Station, Charger, Driver, Vehicle

class EVService(ABC):
    @abstractmethod
    def add_station(self, name, city): ...
    @abstractmethod
    def update_station(self, id, name, city): ...
    @abstractmethod
    def remove_station(self, id): ...
    @abstractmethod
    def search_stations(self, city): ...
    @abstractmethod
    def add_charger(self, station, connector, power, tariff, status): ...
    @abstractmethod
    def update_charger(self, id, station, connector, power, tariff, status): ...
    @abstractmethod
    def remove_charger(self, id): ...
    @abstractmethod
    def search_chargers(self, city, connector): ...
    @abstractmethod
    def register_driver(self, name, email, wallet): ...
    @abstractmethod
    def register_vehicle(self, driver, plate, connectors): ...
    @abstractmethod
    def reserve(self, vehicle, charger, start, end): ...
    @abstractmethod
    def cancel(self, id): ...
    @abstractmethod
    def start_session(self, reservation): ...
    @abstractmethod
    def end_session(self, session, energy): ...

class EVServiceImpl(EVService):
    connection=None
    def __init__(self, connection=None, log=None, actor='Operator'):
        self.connection=connection if connection is not None else DBConnection.get_connection()
        self.log=log if log is not None else ActivityLog()
        self.actor=actor
    @contextmanager
    def tx(self):
        c=self.connection.cursor()
        try:
            c.execute('SET TRANSACTION ISOLATION LEVEL SERIALIZABLE')
            yield c
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise
        finally: c.close()
    def _write_log(self, op, id, **details):
        try: self.log.write(op,id,self.actor,{k:str(v) for k,v in details.items()})
        except Exception as exc:
            # SQL already committed; never claim it rolled back.
            print(f'WARNING: SQL committed but activity logging failed: {exc}')
    @staticmethod
    def _one(c, sql, *args):
        row=c.execute(sql,*args).fetchone()
        if row is None: raise NotFoundError('Record not found')
        return row
    @staticmethod
    def _new(c, sql, *args):
        return int(c.execute(sql,*args).fetchone()[0])
    @staticmethod
    def _status(status):
        if status not in ('Available','Maintenance'): raise ValidationError('Use Available or Maintenance')
        return status
    def _change(self, op, sql, id, *args):
        with self.tx() as c:
            c.execute(sql,*args,id)
            if c.rowcount==0: raise NotFoundError('Record not found')
        self._write_log(op,id)
        return id
    def add_station(self,name,city):
        with self.tx() as c:
            id=self._new(c,'INSERT Station(name,city) OUTPUT INSERTED.id VALUES (?,?)',text(name),text(city))
        self._write_log('add_station',id,name=name,city=city); return id
    def update_station(self,id,name,city):
        return self._change('update_station','UPDATE Station SET name=?,city=? WHERE id=?',id,text(name),text(city))
    def remove_station(self,id):
        return self._change('remove_station','DELETE FROM Station WHERE id=?',id)
    def search_stations(self,city=''):
        with self.tx() as c:
            rows=c.execute('SELECT id,name,city FROM Station WHERE city LIKE ? ORDER BY id','%'+city.strip()+'%').fetchall()
        return [Station(*r) for r in rows]
    def add_charger(self,station,connector,power,tariff,status):
        with self.tx() as c:
            self._one(c,'SELECT id FROM Station WHERE id=?',station)
            self._one(c,'SELECT id FROM ConnectorType WHERE id=?',connector)
            id=self._new(c,'INSERT Charger(station_id,connector_id,power_kw,tariff,status) OUTPUT INSERTED.id VALUES (?,?,?,?,?)',station,connector,number(power,True),number(tariff,True),self._status(status))
        self._write_log('add_charger',id,station=station,connector=connector); return id
    def update_charger(self,id,station,connector,power,tariff,status):
        with self.tx() as c:
            old=self._one(c,'SELECT station_id,connector_id,status FROM Charger WITH (UPDLOCK,HOLDLOCK) WHERE id=?',id)
            self._one(c,'SELECT id FROM Station WHERE id=?',station)
            self._one(c,'SELECT id FROM ConnectorType WHERE id=?',connector)
            if (old[0]!=station or old[1]!=connector) and c.execute('SELECT 1 FROM Reservation WHERE charger_id=?',id).fetchone(): raise LifecycleError('Cannot move or change connector of charger with reservation history')
            if status=='Maintenance' and c.execute("SELECT 1 FROM Reservation WHERE charger_id=? AND status IN ('Requested','Confirmed')",id).fetchone(): raise LifecycleError('Cancel or complete active reservations before maintenance')
            c.execute('UPDATE Charger SET station_id=?,connector_id=?,power_kw=?,tariff=?,status=? WHERE id=?',station,connector,number(power,True),number(tariff,True),self._status(status),id)
        self._write_log('update_charger',id,status=status); return id
    def remove_charger(self,id):
        return self._change('remove_charger','DELETE FROM Charger WHERE id=?',id)
    def search_chargers(self,city='',connector=''):
        with self.tx() as c:
            rows=c.execute('SELECT c.id,c.station_id,c.connector_id,c.power_kw,c.tariff,c.status FROM Charger c JOIN Station s ON s.id=c.station_id JOIN ConnectorType t ON t.id=c.connector_id WHERE s.city LIKE ? AND t.name LIKE ? ORDER BY c.id','%'+city.strip()+'%','%'+connector.strip()+'%').fetchall()
        return [Charger(*r) for r in rows]
    def register_driver(self,name,email,wallet):
        email=text(email)
        if '@' not in email: raise ValidationError('Invalid email')
        with self.tx() as c:
            id=self._new(c,'INSERT Driver(name,email,wallet) OUTPUT INSERTED.id VALUES (?,?,?)',text(name),email,number(wallet))
        self._write_log('register_driver',id); return id
    def register_vehicle(self,driver,plate,connectors):
        if not connectors: raise ValidationError('Select at least one connector')
        with self.tx() as c:
            self._one(c,'SELECT id FROM Driver WHERE id=?',driver)
            for connector in set(connectors): self._one(c,'SELECT id FROM ConnectorType WHERE id=?',connector)
            id=self._new(c,'INSERT Vehicle(driver_id,plate) OUTPUT INSERTED.id VALUES (?,?)',driver,text(plate).upper())
            for connector in set(connectors): c.execute('INSERT VehicleConnector VALUES (?,?)',id,connector)
        self._write_log('register_vehicle',id,driver=driver,connectors=connectors); return id
    def reserve(self,vehicle,charger,start,end):
        slot(start,end)
        with self.tx() as c:
            ch=self._one(c,'SELECT connector_id,status FROM Charger WITH (UPDLOCK,HOLDLOCK) WHERE id=?',charger)
            self._one(c,'SELECT id FROM Vehicle WHERE id=?',vehicle)
            compatible=c.execute('SELECT 1 FROM VehicleConnector WHERE vehicle_id=? AND connector_id=?',vehicle,ch[0]).fetchone() is not None
            overlap=c.execute("SELECT 1 FROM Reservation WITH (UPDLOCK,HOLDLOCK) WHERE charger_id=? AND status IN ('Requested','Confirmed','Completed') AND start_at<? AND end_at>?",charger,end,start).fetchone() is not None
            reservation_rules(overlap,compatible,ch[1])
            id=self._new(c,"INSERT Reservation(vehicle_id,charger_id,start_at,end_at,status) OUTPUT INSERTED.id VALUES (?,?,?,?,'Requested')",vehicle,charger,start,end)
            transition('Requested','Confirmed')
            c.execute("UPDATE Reservation SET status='Confirmed' WHERE id=?",id)
        self._write_log('reserve',id,vehicle=vehicle,charger=charger,start=start,end=end,status='Confirmed'); return id
    def cancel(self,id):
        with self.tx() as c:
            r=self._one(c,'SELECT status FROM Reservation WITH (UPDLOCK,HOLDLOCK) WHERE id=?',id)
            transition(r[0],'Cancelled')
            if c.execute('SELECT 1 FROM ChargingSession WHERE reservation_id=?',id).fetchone(): raise LifecycleError('Cannot cancel a started session')
            c.execute("UPDATE Reservation SET status='Cancelled' WHERE id=?",id)
        self._write_log('cancel',id); return id
    def start_session(self,reservation):
        now=datetime.now(timezone.utc).replace(tzinfo=None)
        with self.tx() as c:
            r=self._one(c,'SELECT r.status,r.start_at,r.end_at,ch.tariff,ch.status,r.charger_id FROM Reservation r JOIN Charger ch ON ch.id=r.charger_id WHERE r.id=?',reservation)
            self._one(c,'SELECT id FROM Charger WITH (UPDLOCK,HOLDLOCK) WHERE id=?',r[5])
            if r[0]!='Confirmed': raise LifecycleError('Reservation must be confirmed')
            if r[4]=='Maintenance': raise MaintenanceError('Charger is under maintenance')
            if not r[1]<=now<r[2]: raise LifecycleError('Current UTC time is outside reservation slot')
            if c.execute('SELECT 1 FROM ChargingSession WHERE reservation_id=?',reservation).fetchone(): raise LifecycleError('Session already exists')
            if c.execute('SELECT 1 FROM ChargingSession s JOIN Reservation r ON r.id=s.reservation_id WHERE r.charger_id=? AND s.ended_at IS NULL',r[5]).fetchone(): raise LifecycleError('Charger has an active session')
            id=self._new(c,'INSERT ChargingSession(reservation_id,started_at,tariff) OUTPUT INSERTED.id VALUES (?,?,?)',reservation,now,r[3])
        self._write_log('start_session',id,reservation=reservation); return id
    def end_session(self,session,energy):
        energy=number(energy,places=3)
        with self.tx() as c:
            r=self._one(c,'SELECT s.ended_at,s.tariff,r.id,r.status,d.id,d.wallet FROM ChargingSession s JOIN Reservation r ON r.id=s.reservation_id JOIN Vehicle v ON v.id=r.vehicle_id JOIN Driver d WITH (UPDLOCK,HOLDLOCK) ON d.id=v.driver_id WHERE s.id=?',session)
            if r[0] is not None: raise LifecycleError('Session already ended')
            transition(r[3],'Completed')
            amount=invoice(energy,r[1],r[5])
            c.execute('UPDATE ChargingSession SET ended_at=SYSUTCDATETIME(),energy=? WHERE id=?',energy,session)
            c.execute('UPDATE Driver SET wallet=wallet-? WHERE id=?',amount,r[4])
            id=self._new(c,'INSERT Invoice(session_id,amount) OUTPUT INSERTED.id VALUES (?,?)',session,amount)
            c.execute("UPDATE Reservation SET status='Completed' WHERE id=?",r[2])
        self._write_log('end_session',id,session=session,energy=energy,amount=amount)
        return id,amount
    def report(self,name):
        if name not in REPORTS: raise ValidationError('Unknown report')
        with self.tx() as c: return [tuple(r) for r in c.execute(REPORTS[name]).fetchall()]
    def list_records(self,kind):
        queries={'connectors':'SELECT * FROM ConnectorType','drivers':'SELECT * FROM Driver','vehicles':'SELECT * FROM Vehicle','reservations':'SELECT * FROM Reservation','sessions':'SELECT * FROM ChargingSession','invoices':'SELECT * FROM Invoice'}
        if kind not in queries: raise ValidationError('Unknown record type')
        with self.tx() as c: return [tuple(r) for r in c.execute(queries[kind]).fetchall()]
    def top_up(self,driver,amount):
        return self._change('top_up','UPDATE Driver SET wallet=wallet+? WHERE id=?',driver,number(amount,True))
