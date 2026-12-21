USE SmartEV;
GO
SELECT * FROM dbo.StationUtilisation ORDER BY id;
SELECT st.city, COALESCE(SUM(i.amount),0) AS revenue FROM Station st LEFT JOIN Charger c ON c.station_id=st.id LEFT JOIN Reservation r ON r.charger_id=c.id LEFT JOIN ChargingSession s ON s.reservation_id=r.id LEFT JOIN Invoice i ON i.session_id=s.id GROUP BY st.city ORDER BY revenue DESC,st.city;
SELECT d.id,d.name,COALESCE(SUM(CASE WHEN s.ended_at IS NOT NULL THEN s.energy ELSE 0 END),0) AS energy_kwh FROM Driver d LEFT JOIN Vehicle v ON v.driver_id=d.id LEFT JOIN Reservation r ON r.vehicle_id=v.id LEFT JOIN ChargingSession s ON s.reservation_id=r.id GROUP BY d.id,d.name ORDER BY energy_kwh DESC,d.id;



