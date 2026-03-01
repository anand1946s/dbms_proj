from datetime import datetime
from bson import ObjectId
from db.connection import db

def allocate_room(student_id, room_id, staff_id):

    student_id = ObjectId(student_id)
    room_id = ObjectId(room_id)
    staff_id = ObjectId(staff_id)

    # check student exist
    student = db.students.find_one({"_id": student_id})
    if not student:
        raise ValueError("Student does not exist")

    if student["status"] != "active":
        raise ValueError("Student is not active")

    # check room exist
    room = db.rooms.find_one({"_id": room_id})
    if not room:
        raise ValueError("Room does not exist")

    # check staff exist
    staff = db.staff.find_one({"_id": staff_id})
    if not staff:
        raise ValueError("Staff does not exist")

    # no double allocation
    existing = db.allocations.find_one({
        "student_id": student_id,
        "vacated_date": None
    })

    if existing:
        raise ValueError("Student already has an active allocation")

    # room capacity check
    current_count = db.allocations.count_documents({
        "room_id": room_id,
        "vacated_date": None
    })

    if current_count >= room["capacity"]:
        raise ValueError("Room is full")

    # inserting
    db.allocations.insert_one({
        "student_id": student_id,
        "room_id": room_id,
        "allocated_date": datetime.utcnow(),
        "vacated_date": None,
        "allocated_by": staff_id
    })

    # update room status
    if current_count + 1 >= room["capacity"]:
        db.rooms.update_one(
            {"_id": room_id},
            {"$set": {"status": "full"}}
        )

    return "Room allocated successfully"

def vacate_room(student_id):

    student_id = ObjectId(student_id)

    allocation = db.allocations.find_one({
        "student_id": student_id,
        "vacated_date": None
    })

    if not allocation:
        raise ValueError("No active allocation found")

    room_id = allocation["room_id"]

    # Mark as vacated
    db.allocations.update_one(
        {"_id": allocation["_id"]},
        {"$set": {"vacated_date": datetime.utcnow()}}
    )

    # Check room occupancy after vacating
    remaining = db.allocations.count_documents({
        "room_id": room_id,
        "vacated_date": None
    })

    if remaining < db.rooms.find_one({"_id": room_id})["capacity"]:
        db.rooms.update_one(
            {"_id": room_id},
            {"$set": {"status": "available"}}
        )

    return "Room vacated successfully"

def get_student_allocation(student_id):
    student_id = ObjectId(student_id)

    allocation = db.allocations.find_one({
        "student_id": student_id,
        "vacated_date": None
    })

    return allocation


def list_active_allocations():
    return list(db.allocations.find({"vacated_date": None}))