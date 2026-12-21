# PetCare – Veterinary Clinic Database Management System

## Project Overview

PetCare is a Veterinary Clinic Database Management System developed using Python, Flask, and MySQL. It helps manage veterinary clinic information, including pet owners, pets, doctors, services, appointments, treatments, vaccinations, and payments.

The project focuses on database management and demonstrates important SQL concepts through a simple web-based interface.

## Technologies Used

- **Frontend:** HTML, CSS, Jinja2
- **Backend:** Python, Flask
- **Database:** MySQL
- **Database Connector:** MySQL Connector/Python

## Features

### Dashboard
- Displays an overview of clinic records.
- Shows counts of owners, pets, doctors, and appointments.

### Owner Management
- Add new owners.
- View owner records.
- Search owners by name or phone number.
- Edit owner information.
- Delete owner records.

### Pet Management
- Add new pets and associate them with owners.
- View pet information.
- Search pets by name.
- Filter pets by animal type.
- Edit and delete pet records.

### Other Modules
- View doctor information.
- View available veterinary services.
- View appointment records with search and filters.
- View treatment history.
- View vaccination records and due dates.
- View payment information.

### Reports
The reports section provides information about:
- Pets grouped by animal type.
- Number of pets registered under each owner.
- Doctor appointment workload.
- Payment summaries.
- Upcoming vaccinations.

## Database Design

The project uses nine MySQL tables:

1. `owners`
2. `pets`
3. `doctors`
4. `services`
5. `appointments`
6. `appointment_services`
7. `treatments`
8. `vaccinations`
9. `payments`

Primary keys and foreign keys establish relationships between tables. Constraints help maintain data integrity.

## SQL Concepts Demonstrated

- Database and table creation
- Primary keys and foreign keys
- NOT NULL, UNIQUE, DEFAULT, and CHECK constraints
- INSERT, SELECT, UPDATE, and DELETE
- WHERE, AND, OR, LIKE, BETWEEN, and DISTINCT
- ORDER BY and LIMIT
- Aggregate functions: COUNT, SUM, AVG, MIN, and MAX
- GROUP BY and HAVING
- INNER JOIN, LEFT JOIN, and RIGHT JOIN
- Subqueries
- Views
- Indexes and EXPLAIN
- Transactions, COMMIT, ROLLBACK, and SAVEPOINT
- SQL reports and data analysis

## Project Structure

```text
PetCare/
│
├── app.py
├── database.py
├── config.py
├── config.example.py
├── requirements.txt
├── README.md
│
├── database/
│   ├── schema.sql
│   ├── sample_data.sql
│   ├── views.sql
│   ├── indexes.sql
│   └── reports.sql
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── owners.html
│   ├── pets.html
│   ├── edit_pet.html
│   ├── doctors.html
│   ├── services.html
│   ├── appointments.html
│   ├── treatments.html
│   ├── vaccinations.html
│   ├── payments.html
│   └── reports.html
│
└── static/
    └── css/
        └── style.css
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PetCare
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

- Install and start MySQL Server.
- Create a database named `petcare_db`.
- Execute the SQL scripts in the following order:

```text
1. schema.sql
2. sample_data.sql
3. views.sql
4. indexes.sql
5. reports.sql
```

### 6. Configure database credentials

Create a local `config.py` file using the structure provided in `config.example.py`.

Update the host, username, password, database name, and port according to your MySQL configuration.

Do not upload your actual database password to GitHub.

### 7. Run the application

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

## Learning Objectives

This project demonstrates how Python and Flask can interact with a MySQL database to perform database operations through a web application. It also provides practical experience with relational database design, SQL queries, table relationships, constraints, and reporting.

## Future Enhancements

- Appointment booking and management.
- Role-based authentication.
- Improved reporting and data visualization.
- Online appointment scheduling.

## Author

Chaitali Narendra Raut. 