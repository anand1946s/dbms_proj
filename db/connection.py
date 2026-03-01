from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "hostel_management"

try:
    client = MongoClient(MONGO_URI)
    client.admin.command("ping")  # Test connection
    print("Connected to MongoDB successfully.")
except ConnectionFailure:
    print("Failed to connect to MongoDB.")
    raise

db = client[DB_NAME]

def create_indexes():
    db.staff.create_index("email", unique=True)
    db.rooms.create_index("room_no", unique=True)
    db.payments.create_index("receipt_no", unique=True)

    db.allocations.create_index(
        [("student_id", 1)],
        unique=True,
        partialFilterExpression={"vacated_date": None}
    )

create_indexes()