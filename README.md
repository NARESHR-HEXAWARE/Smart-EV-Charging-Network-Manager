# ⚡ Smart EV Charging Network Manager

## Final Capstone Project – Python and SQL Server

![Python](https://img.shields.io/badge/Python-3.13-blue)
![SQL Server](https://img.shields.io/badge/Database-SQL%20Server-red)
![Architecture](https://img.shields.io/badge/Architecture-Layered-green)
![Methodology](https://img.shields.io/badge/Methodology-Agile-orange)
![Testing](https://img.shields.io/badge/Testing-Unittest-purple)

---

## 1. Project Overview

The Smart EV Charging Network Manager is a database-driven application developed to simplify electric vehicle charging station management.

The application provides an integrated platform for managing charging stations, chargers, drivers, vehicles, reservations, charging sessions, billing and analytical reports.

The project uses Python for application development and Microsoft SQL Server for relational database management.

---

## 2. Problem Statement

With the increasing adoption of electric vehicles, efficient management of charging infrastructure has become essential.

EV drivers and charging station operators face several challenges:

- Difficulty identifying compatible charging stations.
- Overlapping charging reservations.
- Lack of organised charger availability information.
- Difficulty managing charging costs and payments.
- Inefficient management of charging infrastructure.
- Limited access to operational and revenue reports.

The proposed system addresses these challenges through a centralised charging management application.

---

## 3. Project Objectives

- Manage EV charging stations and chargers.
- Register drivers and vehicles.
- Identify compatible charging connectors.
- Prevent overlapping reservations.
- Manage charging sessions.
- Automatically calculate charging invoices.
- Maintain driver wallet balances.
- Generate analytical reports.
- Ensure database integrity.
- Implement automated software testing.

---

## 4. Agile Development Methodology

The project follows an incremental development approach based on Agile methodology.

The development process is organised into three sprints.

### Sprint 1 – Requirement Analysis and Database Design

- Analyse functional requirements.
- Identify entities and relationships.
- Design the ER diagram.
- Create a normalised relational database.
- Implement primary and foreign keys.
- Implement database constraints.
- Insert sample records.

### Sprint 2 – Python Application Development

- Create the layered project architecture.
- Implement entity classes.
- Establish SQL Server connectivity.
- Implement station and charger management.
- Implement driver and vehicle registration.
- Develop custom exception classes.
- Implement CRUD operations.

### Sprint 3 – Business Logic, Reporting and Testing

- Implement reservation management.
- Validate connector compatibility.
- Prevent overlapping reservations.
- Implement charging sessions.
- Calculate invoices and wallet deductions.
- Generate analytical reports.
- Implement unit and integration testing.
- Prepare project documentation.

### Agile Development Workflow

```mermaid
flowchart LR
    A[Requirement Analysis] --> B[Product Backlog]
    B --> C[Sprint Planning]
    C --> D[Development]
    D --> E[Testing]
    E --> F[Sprint Review]
    F --> G[Improvement]
    G --> C
```

---

## 5. Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.13 | Application development |
| Microsoft SQL Server | Relational database management |
| PyODBC | Python and SQL Server connectivity |
| SQL | Database operations and reporting |
| SSMS | Database administration |
| Visual Studio Code | Application development |
| Unittest | Automated software testing |
| Git | Version control |
| GitHub | Source code management |
| ConfigParser | Database configuration management |
| Decimal | Monetary calculations |

---

## 6. System Architecture

The application follows a layered architecture to ensure modularity, maintainability and separation of responsibilities.

```mermaid
flowchart TD
    A[User] --> B[Main Module]
    B --> C[DAO and Service Layer]
    C --> D[Entity Layer]
    C --> E[Business Rules]
    C --> F[Exception Handling]
    C --> G[Utility and Connection Layer]
    G --> H[PyODBC]
    H --> I[Microsoft SQL Server]
    I --> J[SmartEV Database]
```

### Architecture Layers

| Layer | Responsibility |
|-------|----------------|
| Entity Layer | Represents application entities using Python classes |
| DAO Layer | Handles database operations |
| Service Layer | Implements application business logic |
| Exception Layer | Handles invalid operations and business rule violations |
| Utility Layer | Establishes database connectivity |
| Main Layer | Provides the console-based user interface |
| Testing Layer | Validates application functionality |

---

## 7. Entity Relationship Diagram

The relational database consists of nine tables designed using Third Normal Form principles.

```mermaid
erDiagram

    Station ||--o{ Charger : contains
    ConnectorType ||--o{ Charger : supports
    Driver ||--o{ Vehicle : owns
    Vehicle ||--o{ VehicleConnector : supports
    ConnectorType ||--o{ VehicleConnector : maps
    Vehicle ||--o{ Reservation : makes
    Charger ||--o{ Reservation : receives
    Reservation ||--o| ChargingSession : generates
    ChargingSession ||--o| Invoice : produces

    Station {
        int id PK
        string name
        string city
    }

    ConnectorType {
        int id PK
        string name
    }

    Charger {
        int id PK
        int station_id FK
        int connector_id FK
        decimal power_kw
        decimal tariff
        string status
    }

    Driver {
        int id PK
        string name
        string email
        decimal wallet
    }

    Vehicle {
        int id PK
        int driver_id FK
        string plate
    }

    VehicleConnector {
        int vehicle_id PK,FK
        int connector_id PK,FK
    }

    Reservation {
        int id PK
        int vehicle_id FK
        int charger_id FK
        datetime start_at
        datetime end_at
        string status
    }

    ChargingSession {
        int id PK
        int reservation_id FK,UK
        datetime started_at
        datetime ended_at
        decimal energy
        decimal tariff
    }

    Invoice {
        int id PK
        int session_id FK,UK
        decimal amount
        datetime issued_at
    }
```

---

## 8. Database Tables

### Master and Reference Tables

| Table | Description |
|-------|-------------|
| Station | Stores charging station information |
| ConnectorType | Stores charging connector categories |
| Charger | Stores charger specifications, tariff and status |
| Driver | Stores driver information and wallet balance |
| Vehicle | Stores registered vehicle information |
| VehicleConnector | Maps vehicles to compatible connector types |

### Transaction Tables

| Table | Description |
|-------|-------------|
| Reservation | Stores charging reservations and time slots |
| ChargingSession | Stores charging duration and energy consumption |
| Invoice | Stores final billing information |

### Database Relationships

| Parent Entity | Child Entity | Relationship |
|---------------|--------------|--------------|
| Station | Charger | One-to-Many |
| ConnectorType | Charger | One-to-Many |
| Driver | Vehicle | One-to-Many |
| Vehicle | VehicleConnector | One-to-Many |
| ConnectorType | VehicleConnector | One-to-Many |
| Vehicle | Reservation | One-to-Many |
| Charger | Reservation | One-to-Many |
| Reservation | ChargingSession | One-to-Zero-or-One |
| ChargingSession | Invoice | One-to-Zero-or-One |

The VehicleConnector junction table establishes a many-to-many relationship between vehicles and connector types.

---

## 9. Functional Requirements

### FR1 – Station and Charger Management

- Add charging stations.
- Update station information.
- Remove eligible stations.
- Search charging stations.
- Add and update chargers.
- Manage charger power ratings and tariffs.
- Maintain charger operational status.

### FR2 – Driver and Vehicle Management

- Register drivers.
- Register vehicles.
- Maintain driver wallet balances.
- Associate vehicles with supported connector types.

### FR3 – Charger Search

- Search chargers by city.
- Filter chargers by connector type.
- Identify compatible charging infrastructure.

### FR4 – Reservation Management

- Reserve charging slots.
- Validate reservation time intervals.
- Prevent overlapping reservations.
- Validate vehicle connector compatibility.
- Cancel reservations.

### FR5 – Charging and Billing

- Start charging sessions.
- End charging sessions.
- Record energy consumption.
- Calculate charging costs.
- Deduct the invoice amount from the driver's wallet.
- Generate invoices.
- Complete reservations.

---

## 10. Business Rules

### BR1 – Prevent Overlapping Reservations

The system prevents multiple active reservations for the same charger during overlapping time intervals.

The overlap condition is:

```text
Existing Start < New End
AND
Existing End > New Start
```

### BR2 – Connector Compatibility

A vehicle can reserve a charger only if the charger connector type is supported by the vehicle.

### BR3 – Maintenance Restriction

Chargers under maintenance cannot be reserved.

### BR4 – Insufficient Wallet Balance

The system prevents billing when the driver's wallet balance is insufficient.

The transaction is rolled back to maintain database consistency.

---

## 11. Application Workflow

```mermaid
flowchart TD
    A[Register Driver] --> B[Register Vehicle]
    B --> C[Select Compatible Connectors]
    C --> D[Search Charger]
    D --> E[Reserve Charging Slot]
    E --> F{Business Rules Valid?}
    F -->|No| G[Reject Reservation]
    F -->|Yes| H[Confirm Reservation]
    H --> I[Start Charging Session]
    I --> J[End Charging Session]
    J --> K[Calculate Invoice]
    K --> L{Sufficient Wallet Balance?}
    L -->|No| M[Rollback Transaction]
    L -->|Yes| N[Deduct Wallet Balance]
    N --> O[Generate Invoice]
    O --> P[Complete Reservation]
    P --> Q[Update Analytical Reports]
```

---

## 12. Reservation Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Confirmed
    Requested --> Cancelled
    Confirmed --> Cancelled
    Confirmed --> Completed
    Completed --> [*]
    Cancelled --> [*]
```

| Status | Description |
|--------|-------------|
| Requested | Initial reservation request |
| Confirmed | Reservation successfully validated |
| Completed | Charging and billing completed |
| Cancelled | Reservation cancelled |

---

## 13. Invoice Calculation

The charging invoice is calculated based on energy consumption and the applicable tariff.

```text
Invoice Amount = Energy Consumed × Tariff Rate

Remaining Wallet = Initial Wallet - Invoice Amount
```

### Example

| Parameter | Value |
|-----------|-------|
| Energy consumed | 10 kWh |
| Tariff rate | ₹12/kWh |
| Initial wallet balance | ₹500 |
| Invoice amount | ₹120 |
| Remaining wallet balance | ₹380 |

The Decimal data type is used to maintain monetary precision.

---

## 14. Python Programming Concepts Used

| Concept | Implementation |
|---------|----------------|
| Classes and Objects | Entity and service classes |
| Encapsulation | Managing entity attributes |
| Abstraction | Service interfaces |
| Inheritance | Service implementations and custom exceptions |
| Polymorphism | Implementation of service methods |
| Exception Handling | Handling invalid operations |
| Collections | Managing multiple records |
| Loops | Repeated menu execution |
| Conditional Statements | Business rule validation |
| Modular Programming | Separating application responsibilities |
| Database Connectivity | PyODBC |
| Configuration Management | Config.ini |
| Unit Testing | Unittest framework |
| Decimal Arithmetic | Monetary calculations |

---

## 15. SQL Concepts Used

- Data Definition Language (DDL).
- Data Manipulation Language (DML).
- Data Query Language (DQL).
- Primary keys.
- Foreign keys.
- Composite primary keys.
- Unique constraints.
- Check constraints.
- INNER JOIN.
- Aggregate functions.
- GROUP BY.
- ORDER BY.
- SQL views.
- Database normalisation.
- Transaction management.
- COMMIT and ROLLBACK.
- Parameterised SQL queries.

---

## 16. Project Folder Structure

```text
SmartEV/
│
├── entity/
│   └── Entity classes
│
├── dao/
│   ├── service.py
│   ├── rules.py
│   └── reports.py
│
├── exception/
│   └── errors.py
│
├── util/
│   └── connection.py
│
├── main/
│   └── main_module.py
│
├── sql/
│   ├── 01_schema.sql
│   ├── 02_seed.sql
│   └── 03_reports.sql
│
├── tests/
│   ├── test_rules.py
│   └── test_database.py
│
├── docs/
│   ├── ER_diagram.png
│   ├── sprint_board.md
│   └── test_results.txt
│
├── config.ini
├── config.example.ini
├── requirements.txt
├── run.py
└── README.md
```

The structure above highlights the core SQL Server application components.

---

## 17. Installation and Setup

### Prerequisites

Ensure the following software is installed:

- Python 3.13
- Microsoft SQL Server
- SQL Server Management Studio
- ODBC Driver 18 for SQL Server
- Visual Studio Code

### Step 1 – Open the Project

Open the SmartEV project folder in Visual Studio Code.

### Step 2 – Install Dependencies

Open the terminal and execute:

```bash
pip install -r requirements.txt
```

### Step 3 – Configure SQL Server

Open SQL Server Management Studio and connect to your SQL Server instance.

Execute the following SQL scripts in order:

```text
01_schema.sql
02_seed.sql
03_reports.sql
```

These scripts create the database, tables, constraints, sample records and reporting objects.

Execute the setup scripts only against the intended database. Do not reset an existing database containing important records.

### Step 4 – Configure Database Connectivity

Update the SQL section of the config.ini file:

```ini
[sql]
hostname=YOUR_SERVER_NAME
port=
database=SmartEV
username=
password=
trusted=yes
driver=ODBC Driver 18 for SQL Server
```

Replace YOUR_SERVER_NAME with your actual SQL Server instance name.

Keep any other configuration sections required by your local implementation.

### Step 5 – Run the Application

```bash
python run.py
```

The Smart EV Charging Network Manager console menu will appear.

---

## 18. Application Features

| Feature | Description |
|---------|-------------|
| Station Management | Add, update, remove and search stations |
| Charger Management | Manage charging infrastructure |
| Driver Registration | Register new drivers |
| Vehicle Registration | Register vehicles and connector compatibility |
| Charger Search | Search chargers by city and connector |
| Reservation | Reserve charging slots |
| Cancellation | Cancel existing reservations |
| Charging Session | Start and end charging sessions |
| Billing | Calculate invoices |
| Wallet Management | Maintain and deduct wallet balances |
| Station Utilisation | Analyse charging infrastructure usage |
| Revenue Report | Calculate revenue by city |
| Energy Ranking | Rank drivers by energy consumption |
| CSV Export | Export invoice information |

---

## 19. Analytical Reports

### Report 1 – Station Utilisation

Measures the usage of charging infrastructure over a rolling 30-day period.

```text
Utilisation (%) =
(Total Charging Time / Total Installed Charger Time) × 100
```

### Report 2 – Revenue by City

Calculates the total charging revenue generated in each city.

### Report 3 – Driver Energy Ranking

Calculates the total energy consumed by each driver and ranks drivers based on energy consumption.

These reports help charging station operators analyse infrastructure usage and customer charging behaviour.

---

## 20. Database Verification

To verify the application records, execute the following queries in SSMS:

```sql
USE SmartEV;

SELECT * FROM Station;
SELECT * FROM ConnectorType;
SELECT * FROM Charger;
SELECT * FROM Driver;
SELECT * FROM Vehicle;
SELECT * FROM VehicleConnector;
SELECT * FROM Reservation;
SELECT * FROM ChargingSession;
SELECT * FROM Invoice;
```

### Charger Information Using JOIN

```sql
SELECT
    s.name AS StationName,
    s.city,
    c.id AS ChargerID,
    ct.name AS ConnectorType,
    c.power_kw,
    c.tariff,
    c.status
FROM Station s
INNER JOIN Charger c
    ON s.id = c.station_id
INNER JOIN ConnectorType ct
    ON c.connector_id = ct.id;
```

---

## 21. Software Testing

The application uses Python's unittest framework for automated testing.

### Testing Techniques

- Unit testing.
- Integration testing.
- Positive testing.
- Negative testing.
- Boundary value testing.
- Exception testing.
- Business rule validation.

### Test Scenarios

| Test Scenario | Expected Result |
|---------------|-----------------|
| Valid reservation | Reservation accepted |
| Overlapping reservation | Reservation rejected |
| Compatible connector | Reservation accepted |
| Incompatible connector | Compatibility exception |
| Charger under maintenance | Maintenance exception |
| Sufficient wallet balance | Billing successful |
| Insufficient wallet balance | Payment rejected |
| Invoice calculation | Correct billing amount |
| Invoice rounding | Correct monetary precision |
| Reservation lifecycle | Valid status transition |
| Transaction rollback | No partial transaction updates |
| Station utilisation report | Expected utilisation values |
| Revenue report | Expected revenue values |
| Driver energy report | Expected energy ranking |

### Run Unit Tests

```bash
python -m unittest discover -s tests -p "test_rules.py" -v
```

### Run All Tests

In Windows PowerShell:

```powershell
$env:EV_DB_TEST="1"
python -m unittest discover -s tests -v
```

The database integration tests require a freshly seeded test database because they compare report results against predefined expected values.

### Test Results

| Description | Count |
|-------------|-------|
| Total test cases | 24 |
| Unit tests passed | 21 |
| Database integration tests | 3 |
| Integration tests requiring resolution | 3 |

The latest integration test execution produced assertion mismatches against the current database records. A fresh test database is required to determine whether the mismatches are caused by modified sample data or application logic.

### Save Test Results

```powershell
python -m unittest discover -s tests -v 2>&1 | Tee-Object -FilePath test_results.txt
```

---

## 22. Application Screenshots

Add actual execution screenshots to the docs/screenshots directory.

### Main Application Menu

![Main Menu](docs/screenshots/main_menu.png)

### SQL Server Database Tables

![Database Tables](docs/screenshots/database_tables.png)

### Driver Registration

![Driver Registration](docs/screenshots/driver_registration.png)

### Vehicle Registration

![Vehicle Registration](docs/screenshots/vehicle_registration.png)

### Charging Reservation

![Reservation](docs/screenshots/reservation.png)

### Invoice Generation

![Invoice](docs/screenshots/invoice.png)

### Analytical Reports

![Reports](docs/screenshots/reports.png)

### Unit Testing

![Unit Testing](docs/screenshots/unit_testing.png)

---

## 23. Advantages of the System

- Centralised charging station management.
- Reduced reservation conflicts.
- Improved connector compatibility validation.
- Simplified charging and billing operations.
- Consistent relational database management.
- Automated invoice calculation.
- Improved code maintainability.
- Business rule validation.
- Analytical reporting.
- Automated software testing.

---

## 24. Current Limitations

- The application uses a console-based interface.
- Charging sessions are simulated.
- Energy consumption is entered manually.
- Wallet payments are simulated.
- Real-time charger hardware integration is not implemented.
- GPS-based station discovery is not implemented.
- Database integration tests require a controlled test dataset.

---

## 25. Future Enhancements

- Web-based application.
- Android and iOS mobile applications.
- GPS-based charging station discovery.
- Real-time charger availability.
- IoT-enabled charging infrastructure.
- Secure user authentication.
- Online payment gateway integration.
- Automated charging notifications.
- AI-based demand forecasting.
- Predictive charger maintenance.
- Dynamic charging tariffs.
- Cloud database deployment.

---

## 26. Conclusion

The Smart EV Charging Network Manager demonstrates the practical implementation of an end-to-end database-driven application using Python and Microsoft SQL Server.

The project integrates Agile development methodology, relational database design, object-oriented programming, database connectivity, business rule validation, transaction management and automated testing.

The application provides an organised approach to managing electric vehicle charging infrastructure, vehicle registrations, charging reservations, billing and analytical reports.

The modular architecture allows the application to be extended into a more comprehensive EV charging management platform in the future.

---

## 27. Author

**Name:** Naresh R

**Project:** Smart EV Charging Network Manager

**Category:** Python Full Stack / Database Management Capstone

**Training:** Hexaware

---

## 28. Acknowledgement

This project was developed as part of the final capstone training programme to demonstrate practical knowledge of Python programming, SQL Server, Agile methodology, software architecture and automated testing.

---

### ⚡ Smart EV Charging Network Manager

**Efficient Charging | Reliable Reservations | Intelligent Management**
