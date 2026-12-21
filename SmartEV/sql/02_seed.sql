USE SmartEV;
GO
SET XACT_ABORT ON;
BEGIN TRAN;
INSERT Station(name,city) VALUES ('Central','Chennai'),('Marina','Chennai'),('Tech Park','Bengaluru'),('Metro','Hyderabad'),('West','Coimbatore');
INSERT ConnectorType(name) VALUES ('Type 2'),('CCS2'),('CHAdeMO'),('GB/T'),('Type 1');
INSERT Charger(station_id,connector_id,power_kw,tariff,status) VALUES (1,1,22,10,'Available'),(2,2,60,15,'Available'),(3,3,50,12,'Available'),(4,4,30,11,'Available'),(5,5,7,8,'Maintenance');
INSERT Driver(name,email,wallet) VALUES ('Asha','asha@example.com',5000),('Bala','bala@example.com',5000),('Charu','charu@example.com',5000),('Dev','dev@example.com',5000),('Esha','esha@example.com',5000);
INSERT Vehicle(driver_id,plate) VALUES (1,'EV001'),(2,'EV002'),(3,'EV003'),(4,'EV004'),(5,'EV005');
INSERT VehicleConnector VALUES (1,1),(1,2),(2,2),(3,3),(4,4),(5,5);
DECLARE @i INT=0;
WHILE @i<15 BEGIN
 DECLARE @v INT=1+@i%4, @start DATETIME2=DATEADD(day,@i-20,CAST(CAST(SYSUTCDATETIME() AS date) AS datetime2)), @r INT, @s INT, @t DECIMAL(10,2), @a DECIMAL(12,2);
 SELECT @t=tariff FROM Charger WHERE id=@v;
 INSERT Reservation VALUES (@v,@v,@start,DATEADD(hour,1,@start),'Completed'); SET @r=SCOPE_IDENTITY();
 INSERT ChargingSession(reservation_id,started_at,ended_at,energy,tariff) VALUES (@r,@start,DATEADD(hour,1,@start),10,@t); SET @s=SCOPE_IDENTITY();
 SET @a=10*@t; INSERT Invoice(session_id,amount,issued_at) VALUES (@s,@a,DATEADD(hour,1,@start)); UPDATE Driver SET wallet=wallet-@a WHERE id=@v;
 SET @i+=1;
END;
COMMIT;
