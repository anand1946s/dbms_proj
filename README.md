# Hostel Management CLI

A terminal-based Hostel Management System built using **Python**, **PostgreSQL**, and **Rich** for dynamic CLI rendering.

The system supports:

- Staff Management
- Student Management
- Room Management
- Room Allocation
- Payments
- Complaints Tracking

---

# Prerequisites

Ensure the following are installed:

- Python 3.10+
- PostgreSQL (installed and running)
- Git (optional)

---

# Database Setup (Mandatory)

Before running the application, create the database manually.

1. Open PostgreSQL (psql or pgAdmin).
2. Run:
3. Ensure PostgreSQL credentials are:

```python
user : dummy
password : 1234
```

```sql
CREATE DATABASE hostel_db;
```

# Setup

Step1: Clone the repo
```bash
cd dbms_proj

run.bat
```

This script will automatically:

1. Create venv
2. install dependencies
3. create tables
4. seed dummy data
5. launch cli application

```md
dbms_proj/
│
├── cli/                # Rich-based CLI interface
├── services/           # Database service layer
├── db.py               # Database connection config
├── setup_db.py         # Schema + seed creation
├── run.bat             # Automated setup script
├── requirements.txt
└── README.md
```
