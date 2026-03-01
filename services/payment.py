from datetime import datetime
from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from db.connection import db


def add_payment(student_id, amount, fee_type, month, receipt_no):

    student_id = ObjectId(student_id)

    # student should exist
    student = db.students.find_one({"_id": student_id})
    if not student:
        raise ValueError("Student does not exist")

    # validate amount
    if amount <= 0:
        raise ValueError("Amount must be positive")

    # validate fee type
    if fee_type not in ["room", "mess", "other"]:
        raise ValueError("Invalid fee type")

    payment = {
        "student_id": student_id,
        "amount": float(amount),
        "fee_type": fee_type,
        "month": month,
        "paid_on": datetime.utcnow(),
        "receipt_no": receipt_no
    }

    try:
        db.payments.insert_one(payment)
        return "Payment recorded successfully"
    except DuplicateKeyError:
        raise ValueError("Receipt number already exists")
    
def get_student_payments(student_id):
    student_id = ObjectId(student_id)

    return list(db.payments.find({"student_id": student_id}))

def list_all_payments():
    return list(db.payments.find())

def delete_payment(payment_id):
    result = db.payments.delete_one({"_id": ObjectId(payment_id)})

    if result.deleted_count == 0:
        raise ValueError("Payment not found")

