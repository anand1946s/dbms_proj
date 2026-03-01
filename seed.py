from datetime import datetime
from bson import ObjectId
from db.connection import db


def clear_database():
    db.allocations.delete_many({})
    db.payments.delete_many({})
    db.students.delete_many({})
    db.rooms.delete_many({})
    db.staff.delete_many({})
    print("Old data cleared.")


def seed_staff():
    staff_data = [
        {"name": "Anil Kumar", "role": "warden", "email": "anil@hostel.com"},
        {"name": "Meera Nair", "role": "admin", "email": "meera@hostel.com"}
    ]

    result = db.staff.insert_many(staff_data)
    print("Staff seeded.")
    return result.inserted_ids


def seed_rooms():
    rooms_data = [
        {"room_no": "A101", "floor": 1, "type": "double", "capacity": 2, "status": "available"},
        {"room_no": "A102", "floor": 1, "type": "single", "capacity": 1, "status": "available"},
        {"room_no": "B201", "floor": 2, "type": "triple", "capacity": 3, "status": "available"},
    ]

    result = db.rooms.insert_many(rooms_data)
    print("Rooms seeded.")
    return result.inserted_ids


def seed_students():
    students_data = [
        {"name": "Rahul", "dept": "CSE", "year": 2, "phone": "9876543210",
         "joined_date": datetime.utcnow(), "status": "active"},
        {"name": "Arjun", "dept": "ECE", "year": 3, "phone": "9123456780",
         "joined_date": datetime.utcnow(), "status": "active"},
        {"name": "Sneha", "dept": "ME", "year": 1, "phone": "9988776655",
         "joined_date": datetime.utcnow(), "status": "active"},
    ]

    result = db.students.insert_many(students_data)
    print("Students seeded.")
    return result.inserted_ids


def seed_allocations(student_ids, room_ids, staff_ids):
    allocations_data = [
        {
            "student_id": student_ids[0],
            "room_id": room_ids[0],
            "allocated_date": datetime.utcnow(),
            "vacated_date": None,
            "allocated_by": staff_ids[0]
        },
        {
            "student_id": student_ids[1],
            "room_id": room_ids[0],
            "allocated_date": datetime.utcnow(),
            "vacated_date": None,
            "allocated_by": staff_ids[1]
        }
    ]

    db.allocations.insert_many(allocations_data)

    # update room status (A101 now full)
    db.rooms.update_one(
        {"_id": room_ids[0]},
        {"$set": {"status": "full"}}
    )

    print("Allocations seeded.")


def seed_payments(student_ids):
    payments_data = [
        {
            "student_id": student_ids[0],
            "amount": 5000,
            "fee_type": "room",
            "month": "Feb 2025",
            "paid_on": datetime.utcnow(),
            "receipt_no": "RCPT-001"
        },
        {
            "student_id": student_ids[1],
            "amount": 4500,
            "fee_type": "mess",
            "month": "Feb 2025",
            "paid_on": datetime.utcnow(),
            "receipt_no": "RCPT-002"
        }
    ]

    db.payments.insert_many(payments_data)
    print("Payments seeded.")


def run_seed():
    clear_database()
    staff_ids = seed_staff()
    room_ids = seed_rooms()
    student_ids = seed_students()
    seed_allocations(student_ids, room_ids, staff_ids)
    seed_payments(student_ids)
    print("Database seeding completed.")


if __name__ == "__main__":
    run_seed()