# Smart EV Charging Network Manager
Python track | Hexaware final capstone | console application

## Setup on Windows (VS Code)
1. Install Python 3.13, SQL Server, SSMS, Microsoft ODBC Driver 18, MongoDB Community Server (or Docker). In SQL Server Configuration Manager enable TCP/IP and ensure the configured port is listening; restart SQL Server if changed.
2. Extract this ZIP. Open the `SmartEV` folder in VS Code. In its terminal run `py -3.13 -m venv .venv` then `.venv\Scripts\python.exe -m pip install -r requirements.txt`.
3. Open SSMS, connect to your instance, open and execute `sql/01_schema.sql`, then `sql/02_seed.sql`, then `sql/03_reports.sql`. Use a fresh database: scripts are intentionally not destructive or repeatable. The seed expects newly created identity sequences. For a fresh test database replace SmartEV in SQL scripts and config with SmartEVTest.
4. Edit `config.ini`: match SQL host, port, database and ODBC driver. Windows authentication uses trusted=yes; SQL authentication uses trusted=no and your actual username/password. Never publish real credentials. Local development uses TrustServerCertificate=yes; production should use verified certificates.
5. Start MongoDB. If using Docker: `docker run --name smart-ev-mongo -p 127.0.0.1:27017:27017 -d mongo:8.0`. If the container already exists use `docker start smart-ev-mongo`. Adjust URI if needed. The database and collection appear after the first logged operation.
6. Run `.venv\Scripts\python.exe run.py`. Successful startup prints that SQL Server and MongoDB are connected. Use menu 19 to inspect master IDs and records. All reservation inputs use UTC; IST is UTC+05:30.
7. Run `.venv\Scripts\python.exe -m unittest discover -s tests -v`. For live report tests against a fresh disposable seeded database, in PowerShell run `$env:EV_DB_TEST='1'` then repeat the test command. Run these before changing seed data. Reset with `Remove-Item Env:EV_DB_TEST`.

## Design and assumptions
- Nine relational tables: eight requested entities and VehicleConnector junction. See docs/ER_diagram.png. Each entity has private-style attributes, default/parameterised construction and properties. Atomic values, separate master data, no partial/transitive dependency in the junction; historical tariff and invoice amount are transaction snapshots.
- Decimal values, two currency decimal places and three energy decimal places. Currency assumed INR, no taxes. Tariff captured when session starts. Wallet top-up is a simulated local operation, not a payment gateway.
- Reservation intervals are half-open [start,end); Requested is created and immediately Confirmed in the same transaction. Completed slots remain protected against historical double-booking. Start requires current UTC time inside slot. A charger cannot have two active sessions. Cancellation is allowed before a session starts. An insufficient-wallet end operation rolls back all SQL updates; top up and retry. Physical charging is simulated by entering measured energy.
- Station utilisation = completed session seconds within the last 30 days / (installed charger count × 30 days × 24 hours) × 100; includes maintenance capacity in denominator; no chargers means zero. Revenue and driver energy are lifetime totals. Sample sessions span days 20 to 6 before seed execution, so utilisation expected values apply shortly after seeding.
- SQL Server is source of truth. Mutating service operations log once after SQL commit into MongoDB; reads and seed scripts are not logged. MongoDB write failures emit a warning, since independent database engines cannot share this transaction. No durable cross-database retry is implemented. Actor is entered manually; authentication is outside the brief. Record IDs may repeat across entity types; operation distinguishes them.
- Foreign keys restrict deleting stations/chargers with dependent records to preserve billing history. Remove an unused charger first, then its station. Driver names/emails and connector master rows are sample data.
- Class-level static connection is owned by DBConnection; service uses that shared connection. Cursors close after each transaction, connections close on exit. All user values are passed as parameters. Report identifiers select from fixed SQL strings.
- AI assistance: ChatGPT generated the initial implementation and documentation. Review and understand all code before submission. No live database, screenshot or trainer feedback has been fabricated.

## Menu and requirements
FR1: 1–8; FR2: 9–10; FR3: 8; FR4: 11–12; FR5: 13–14; R1–R3: 15–17; MongoDB: 18; supporting record lookup: 19; top up: 20; optional CSV: 21; actor: 22; exit: 0.
BR1 overlap check locks charger and uses serializable transaction; BR2 checks junction; BR3 checks charger status; BR4 checks balance before updating session, wallet, invoice and reservation in a single transaction.

## Demo (10 minutes)
- Show ER diagram and SQL tables; show reports 15–17. Fresh seed: revenue Chennai 1000, Bengaluru 480, Hyderabad 330, Coimbatore 0; energy 40,40,40,30,0 kWh.
- Set actor with 22. Reserve vehicle 1 on charger 1 using a start time a few minutes before current UTC and an end time an hour later. Repeat overlapping booking: error BR1. Try vehicle 2 on charger 1: choose nonoverlapping slot to demonstrate BR2. Try vehicle 5 on charger 5: BR3.
- Start first reservation (13), note session ID. End (14) with 10 kWh; amount INR 100. Show invoice and wallet via 19. For BR4 create another valid reservation after first slot, or on compatible charger 2 during current time. Start, then enter energy large enough to exceed wallet (e.g. 1000 kWh); check no invoice or wallet deduction. Top up or enter corrected energy and retry.
- Show cancellation on unused reservation, Mongo activity counts and date/ID filters, CSV export, invalid menu input and test output.
- Capture real screenshots of schema execution, successful connectivity, menu, overlap rejection, wallet rollback, Mongo log and tests. Add them under docs/screenshots before submission. No screenshots are included because the live environment was not available.

## Sprint delivery
Sprint 1: schema, seed, reports, ER and entity classes. Sprint 2: util, DAO, rules, exceptions and Mongo log. Sprint 3: menu, tests, README and demo. See docs/sprint_board.md. Create your repository, commit actual work and tag sprint-1, sprint-2, sprint-3 at the corresponding milestones; do not claim historic commits or completed trainer reviews that did not occur.

## Verification status
Local Python tests: 21 passed, 3 live SQL report tests skipped (see docs/test_results.txt). Live SQL Server and MongoDB integration is not verified in the generation environment. Execute setup and demo before final submission.
