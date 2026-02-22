from db import get_connection


def seed():
    with get_connection() as conn:
        with conn.cursor() as cur:

            # STAFF
            cur.execute("""
                INSERT INTO staff (name, role, email) VALUES
                ('Admin One', 'admin', 'admin1@hostel.com'),
                ('Admin Two', 'admin', 'admin2@hostel.com'),
                ('Warden A', 'warden', 'wardenA@hostel.com'),
                ('Warden B', 'warden', 'wardenB@hostel.com'),
                ('Warden C', 'warden', 'wardenC@hostel.com')
                ON CONFLICT DO NOTHING;
            """)

            # ROOMS
            cur.execute("""
                INSERT INTO rooms (room_no, floor, type, capacity, status) VALUES
                ('A101', 1, 'single', 1, 'available'),
                ('A102', 1, 'double', 2, 'available'),
                ('B201', 2, 'triple', 3, 'available'),
                ('B202', 2, 'double', 2, 'maintenance'),
                ('C301', 3, 'single', 1, 'available')
                ON CONFLICT DO NOTHING;
            """)

            # STUDENTS
            cur.execute("""
                INSERT INTO students (name, dept, year, phone) VALUES
                ('Rahul', 'CSE', 2, '9876543210'),
                ('Anita', 'ECE', 3, '9876543211'),
                ('Vikram', 'ME', 1, '9876543212'),
                ('Sneha', 'CSE', 4, '9876543213'),
                ('Arjun', 'EEE', 2, '9876543214')
                ON CONFLICT DO NOTHING;
            """)

            # ALLOCATIONS
            cur.execute("""
                INSERT INTO allocations (student_id, room_id, allocated_by)
                VALUES
                (1, 1, 1),
                (2, 2, 3),
                (3, 3, 3),
                (4, 2, 1),
                (5, 5, 4)
                ON CONFLICT DO NOTHING;
            """)

            # PAYMENTS
            cur.execute("""
                INSERT INTO payments (student_id, amount, fee_type, month, receipt_no)
                VALUES
                (1, 5000, 'room', 'Feb 2025', 'R001'),
                (2, 4500, 'room', 'Feb 2025', 'R002'),
                (3, 4000, 'mess', 'Feb 2025', 'R003'),
                (4, 5000, 'room', 'Feb 2025', 'R004'),
                (5, 4500, 'other', 'Feb 2025', 'R005')
                ON CONFLICT DO NOTHING;
            """)

            # COMPLAINTS
            cur.execute("""
                INSERT INTO complaints (student_id, description)
                VALUES
                (1, 'Fan not working'),
                (2, 'Water leakage'),
                (3, 'WiFi slow'),
                (4, 'Light flickering'),
                (5, 'Broken chair')
                ON CONFLICT DO NOTHING;
            """)

        conn.commit()


if __name__ == "__main__":
    seed()
    print("Seed data inserted.")