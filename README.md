# Hostel Management CLI

A terminal-based Hostel Management System built using **Python**, **MongoDB**, and **Rich** for dynamic CLI rendering.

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
- MongoDB community edition
- Mongosh (running)
- Git (optional)

---

# Database Setup (Mandatory)

Mongo server must be running before opening the application

# Setup

Step1: Clone the repo
```bash
cd dbms_proj

run.bat
```

This script will automatically:

1. Create venv
2. install dependencies
3. create collections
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
