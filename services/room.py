from bson import ObjectId
from db.connection import db

def create_room(room_no, floor, room_type, capacity):
    if room_type not in ["single", "double", "triple"]:
        raise ValueError("Invalid room type")

    if capacity <= 0:
        raise ValueError("Capacity must be positive")

    room = {
        "room_no": room_no,
        "floor": floor,
        "type": room_type,
        "capacity": capacity,
        "status": "available"
    }

    result = db.rooms.insert_one(room)
    return str(result.inserted_id)

def get_room(room_id):
    room = db.rooms.find_one({"_id": ObjectId(room_id)})
    if not room:
        raise ValueError("Room not found")
    return room

def list_rooms():
    return list(db.rooms.find())

def update_room(room_id, update_data):
    result = db.rooms.update_one(
        {"_id": ObjectId(room_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise ValueError("Room not found")
    
def delete_room(room_id):
    active_alloc = db.allocations.find_one({
        "room_id": ObjectId(room_id),
        "vacated_date": None
    })

    if active_alloc:
        raise ValueError("Cannot delete room with active allocations")

    result = db.rooms.delete_one({"_id": ObjectId(room_id)})

    if result.deleted_count == 0:
        raise ValueError("Room not found")