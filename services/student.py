from datetime import datetime
from bson import ObjectId
from db.connection import db

def create_student(name, dept, year, phone):
    if year < 1 or year > 4:
        raise ValueError("Year must be between 1 and 4")

    student = {
        "name": name,
        "dept": dept,
        "year": year,
        "phone": phone,
        "joined_date": datetime.utcnow(),
        "status": "active"
    }

    result = db.students.insert_one(student)
    return str(result.inserted_id)

def get_student(student_id):
    student = db.students.find_one({"_id": ObjectId(student_id)})
    if not student:
        raise ValueError("Student not found")
    return student

def list_students():
    return list(db.students.find())

def update_student(student_id, update_data):
    result = db.students.update_one(
        {"_id": ObjectId(student_id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise ValueError("Student not found")
    
def delete_student(student_id):
    active_alloc = db.allocations.find_one({ #check if atcive allocation
        "student_id": ObjectId(student_id),
        "vacated_date": None
    })

    if active_alloc:
        raise ValueError("Cannot delete student with active room allocation")

    result = db.students.delete_one({"_id": ObjectId(student_id)})

    if result.deleted_count == 0:
        raise ValueError("Student not found")