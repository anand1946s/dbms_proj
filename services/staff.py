from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from db.connection import db

def create_staff(name, role, email):
    if role not in ["admin", "warden"]:
        raise ValueError("Invalid role")

    staff = {
        "name": name,
        "role": role,
        "email": email
    }

    try:
        result = db.staff.insert_one(staff)
        return str(result.inserted_id)
    except DuplicateKeyError:
        raise ValueError("Email already exists")
    
def get_staff(staff_id):
    staff = db.staff.find_one({"_id": ObjectId(staff_id)})
    if not staff:
        raise ValueError("Staff not found")
    return staff


def list_staff():
    return list(db.staff.find())

def update_staff(staff_id, update_data):
    if "role" in update_data:
        if update_data["role"] not in ["admin", "warden"]:
            raise ValueError("Invalid role")

    try:
        result = db.staff.update_one(
            {"_id": ObjectId(staff_id)},
            {"$set": update_data}
        )
    except DuplicateKeyError:
        raise ValueError("Email already exists")

    if result.matched_count == 0:
        raise ValueError("Staff not found")
    

def delete_staff(staff_id):
    allocation = db.allocations.find_one({
        "allocated_by": ObjectId(staff_id)
    })

    if allocation:
        raise ValueError("Cannot delete staff who performed allocations")

    result = db.staff.delete_one({"_id": ObjectId(staff_id)})

    if result.deleted_count == 0:
        raise ValueError("Staff not found")