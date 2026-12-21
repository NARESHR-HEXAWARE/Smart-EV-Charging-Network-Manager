from datetime import datetime
from dao.service import EVServiceImpl
from exception import EVError
from util.connection import DBConnection, MongoConnection
import csv

def read(label): return input(label+': ').strip()
def ident(label):
    n=int(read(label))
    if n<=0: raise ValueError('ID must be positive')
    return n
def date(label): return datetime.strptime(read(label+' (UTC YYYY-MM-DD HH:MM)'),'%Y-%m-%d %H:%M')
def show(rows):
    if not rows: print('No records found')
    for r in rows: print(vars(r) if hasattr(r,'__dict__') else r)
def charger_args(): return ident('Station ID'),ident('Connector ID'),read('Power kW'),read('Tariff per kWh'),read('Available or Maintenance')
class MainModule:
    @staticmethod
    def main():
        try:
            s=EVServiceImpl()
            MongoConnection.database().command('ping')
            print('SQL Server connected.')
        except Exception as e:
            print('Connection failed:',e); DBConnection.close(); MongoConnection.close(); return
        def activity():
            mode=read('Filter: all/id/date')
            if mode=='id': show(s.log.find(record_id=ident('Record ID')))
            elif mode=='date': show(s.log.find(start=date('From'),end=date('To')))
            elif mode=='all': show(s.log.find())
            else: raise ValueError('Invalid filter')
            show(s.log.counts())
        def export():
            with open('invoices.csv','w',newline='',encoding='utf-8') as f:
                writer=csv.writer(f); writer.writerow(['id','session_id','amount','issued_at']); writer.writerows(s.list_records('invoices'))
            return 'Saved invoices.csv'
        actions={
          '1':('Add station',lambda:s.add_station(read('Name'),read('City'))),
          '2':('Update station',lambda:s.update_station(ident('Station ID'),read('Name'),read('City'))),
          '3':('Remove station',lambda:s.remove_station(ident('Station ID'))),
          '4':('Search stations',lambda:show(s.search_stations(read('City or blank')))),
          '5':('Add charger',lambda:s.add_charger(*charger_args())),
          '6':('Update charger',lambda:s.update_charger(ident('Charger ID'),*charger_args())),
          '7':('Remove charger',lambda:s.remove_charger(ident('Charger ID'))),
          '8':('Search chargers',lambda:show(s.search_chargers(read('City or blank'),read('Connector or blank')))),
          '9':('Register driver',lambda:s.register_driver(read('Name'),read('Email'),read('Initial wallet'))),
          '10':('Register vehicle',lambda:s.register_vehicle(ident('Driver ID'),read('Plate'),[int(x) for x in read('Connector IDs comma separated').split(',')])),
          '11':('Reserve charger',lambda:s.reserve(ident('Vehicle ID'),ident('Charger ID'),date('Start'),date('End'))),
          '12':('Cancel reservation',lambda:s.cancel(ident('Reservation ID'))),
          '13':('Start session',lambda:s.start_session(ident('Reservation ID'))),
          '14':('End session and invoice',lambda:s.end_session(ident('Session ID'),read('Energy kWh'))),
          '15':('Station utilisation',lambda:show(s.report('utilisation'))),
          '16':('Revenue by city',lambda:show(s.report('revenue'))),
          '17':('Drivers ranked by energy',lambda:show(s.report('energy'))),
          '18':('Activity log and counts',activity),
          '19':('List records',lambda:show(s.list_records(read('connectors/drivers/vehicles/reservations/sessions/invoices')))),
          '20':('Top up wallet',lambda:s.top_up(ident('Driver ID'),read('Amount'))),
          '21':('Export invoices CSV',export),
          '22':('Set activity actor',lambda:setattr(s,'actor',read('Actor name or ID') or 'Operator'))}
        try:
            while True:
                print('\n=== SMART EV CHARGING NETWORK ===')
                for k,(name,_) in actions.items(): print(f'{k}. {name}')
                print('0. Exit')
                try:
                    choice=read('Choice')
                    if choice=='0': break
                    if choice not in actions: print('Invalid choice'); continue
                    result=actions[choice][1]()
                    if result is not None: print('Success:',result)
                except (EVError,ValueError) as e: print('Error:',e)
                except (KeyboardInterrupt,EOFError): break
                except Exception as e: print('Operation failed (check database constraints or connectivity):',e)
        finally: DBConnection.close(); MongoConnection.close()
if __name__=='__main__': MainModule.main()
