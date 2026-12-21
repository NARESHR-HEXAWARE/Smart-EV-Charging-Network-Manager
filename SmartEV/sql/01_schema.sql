IF DB_ID('SmartEV') IS NULL CREATE DATABASE SmartEV;
GO
USE SmartEV;
GO
CREATE TABLE Station(id INT IDENTITY PRIMARY KEY, name NVARCHAR(100) NOT NULL, city NVARCHAR(100) NOT NULL, UNIQUE(name,city));
CREATE TABLE ConnectorType(id INT IDENTITY PRIMARY KEY, name NVARCHAR(50) NOT NULL UNIQUE);
CREATE TABLE Charger(id INT IDENTITY PRIMARY KEY, station_id INT NOT NULL REFERENCES Station(id), connector_id INT NOT NULL REFERENCES ConnectorType(id), power_kw DECIMAL(10,2) NOT NULL CHECK(power_kw>0), tariff DECIMAL(10,2) NOT NULL CHECK(tariff>0), status VARCHAR(20) NOT NULL CHECK(status IN ('Available','Maintenance')));
CREATE TABLE Driver(id INT IDENTITY PRIMARY KEY, name NVARCHAR(100) NOT NULL, email NVARCHAR(150) NOT NULL UNIQUE, wallet DECIMAL(12,2) NOT NULL CHECK(wallet>=0));
CREATE TABLE Vehicle(id INT IDENTITY PRIMARY KEY, driver_id INT NOT NULL REFERENCES Driver(id), plate NVARCHAR(30) NOT NULL UNIQUE);
CREATE TABLE VehicleConnector(vehicle_id INT NOT NULL REFERENCES Vehicle(id), connector_id INT NOT NULL REFERENCES ConnectorType(id), PRIMARY KEY(vehicle_id,connector_id));
CREATE TABLE Reservation(id INT IDENTITY PRIMARY KEY, vehicle_id INT NOT NULL REFERENCES Vehicle(id), charger_id INT NOT NULL REFERENCES Charger(id), start_at DATETIME2 NOT NULL, end_at DATETIME2 NOT NULL, status VARCHAR(20) NOT NULL CHECK(status IN ('Requested','Confirmed','Completed','Cancelled')), CHECK(end_at>start_at));
CREATE INDEX IX_Reservation_slot ON Reservation(charger_id,start_at,end_at,status);
CREATE TABLE ChargingSession(id INT IDENTITY PRIMARY KEY, reservation_id INT NOT NULL UNIQUE REFERENCES Reservation(id), started_at DATETIME2 NOT NULL, ended_at DATETIME2 NULL, energy DECIMAL(12,3) NULL CHECK(energy>=0), tariff DECIMAL(10,2) NOT NULL CHECK(tariff>0), CHECK(ended_at IS NULL OR ended_at>=started_at));
CREATE TABLE Invoice(id INT IDENTITY PRIMARY KEY, session_id INT NOT NULL UNIQUE REFERENCES ChargingSession(id), amount DECIMAL(12,2) NOT NULL CHECK(amount>=0), issued_at DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME());
GO
CREATE VIEW dbo.StationUtilisation AS
WITH bounds AS (SELECT SYSUTCDATETIME() AS finish, DATEADD(day,-30,SYSUTCDATETIME()) AS begin_at),
usage_by_charger AS (SELECT r.charger_id,SUM(CAST(DATEDIFF_BIG(second,CASE WHEN s.started_at<b.begin_at THEN b.begin_at ELSE s.started_at END,CASE WHEN s.ended_at>b.finish THEN b.finish ELSE s.ended_at END) AS DECIMAL(20,2))) AS seconds_used FROM ChargingSession s JOIN Reservation r ON r.id=s.reservation_id CROSS JOIN bounds b WHERE s.ended_at>b.begin_at AND s.started_at<b.finish GROUP BY r.charger_id)
SELECT st.id,st.name,st.city,CAST(COALESCE(100.0*SUM(COALESCE(u.seconds_used,0))/NULLIF(COUNT(c.id)*2592000.0,0),0) AS DECIMAL(10,4)) AS utilisation_pct FROM Station st LEFT JOIN Charger c ON c.station_id=st.id LEFT JOIN usage_by_charger u ON u.charger_id=c.id GROUP BY st.id,st.name,st.city;
GO
