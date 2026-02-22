from db import get_connection
from seed_data import seed

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS staff (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(20) CHECK (role IN ('admin', 'warden')),
    email VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS rooms (
    id SERIAL PRIMARY KEY,
    room_no VARCHAR(10) UNIQUE NOT NULL,
    floor INTEGER NOT NULL,
    type VARCHAR(20) CHECK (type IN ('single', 'double', 'triple')),
    capacity INTEGER NOT NULL CHECK (capacity > 0),
    status VARCHAR(20) DEFAULT 'available'
        CHECK (status IN ('available', 'full', 'maintenance'))
);

CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    dept VARCHAR(50),
    year INTEGER CHECK (year BETWEEN 1 AND 4),
    phone VARCHAR(15),
    joined_date DATE DEFAULT CURRENT_DATE,
    status VARCHAR(20) DEFAULT 'active'
        CHECK (status IN ('active', 'vacated'))
);

CREATE TABLE IF NOT EXISTS allocations (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    room_id INTEGER NOT NULL REFERENCES rooms(id) ON DELETE CASCADE,
    allocated_date DATE DEFAULT CURRENT_DATE,
    vacated_date DATE,
    allocated_by INTEGER REFERENCES staff(id)
);

CREATE TABLE IF NOT EXISTS payments (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    amount NUMERIC(10,2) NOT NULL CHECK (amount > 0),
    fee_type VARCHAR(30) CHECK (fee_type IN ('room', 'mess', 'other')),
    paid_on DATE DEFAULT CURRENT_DATE,
    month VARCHAR(20),
    receipt_no VARCHAR(50) UNIQUE
);

CREATE TABLE IF NOT EXISTS complaints (
    id SERIAL PRIMARY KEY,
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    description TEXT,
    status VARCHAR(20) DEFAULT 'open'
        CHECK (status IN ('open', 'in_progress', 'resolved')),
    raised_on TIMESTAMP DEFAULT NOW(),
    resolved_on TIMESTAMP
);
"""

def setup_database():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(SCHEMA_SQL)
        conn.commit()
    seed()

if __name__ == "__main__":
    setup_database()
    print("Database setup completed.")