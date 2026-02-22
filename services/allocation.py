from db import get_connection


def allocate_room(student_id, room_id, staff_id):
    with get_connection() as conn:
        with conn.cursor() as cur:

            # 1️⃣ Check if student already allocated (active)
            cur.execute("""
                SELECT id FROM allocations
                WHERE student_id = %s AND vacated_date IS NULL
            """, (student_id,))
            if cur.fetchone():
                raise Exception("Student already allocated to a room.")

            # 2️⃣ Check room status and capacity
            cur.execute("""
                SELECT capacity, status FROM rooms WHERE id = %s
            """, (room_id,))
            room = cur.fetchone()

            if not room:
                raise Exception("Room does not exist.")

            capacity, status = room

            if status == "maintenance":
                raise Exception("Room is under maintenance.")

            # 3️⃣ Count current occupants
            cur.execute("""
                SELECT COUNT(*) FROM allocations
                WHERE room_id = %s AND vacated_date IS NULL
            """, (room_id,))
            current_count = cur.fetchone()[0]

            if current_count >= capacity:
                raise Exception("Room is full.")

            # 4️⃣ Insert allocation
            cur.execute("""
                INSERT INTO allocations (student_id, room_id, allocated_by)
                VALUES (%s, %s, %s)
                RETURNING id
            """, (student_id, room_id, staff_id))

            allocation_id = cur.fetchone()[0]

            # 5️⃣ If room becomes full, update status
            if current_count + 1 == capacity:
                cur.execute("""
                    UPDATE rooms SET status = 'full' WHERE id = %s
                """, (room_id,))

        conn.commit()
        return allocation_id
    
def vacate_room(student_id):
    with get_connection() as conn:
        with conn.cursor() as cur:

            # Find active allocation
            cur.execute("""
                SELECT id, room_id FROM allocations
                WHERE student_id = %s AND vacated_date IS NULL
            """, (student_id,))
            allocation = cur.fetchone()

            if not allocation:
                raise Exception("Student is not currently allocated.")

            allocation_id, room_id = allocation

            # Mark vacated
            cur.execute("""
                UPDATE allocations
                SET vacated_date = CURRENT_DATE
                WHERE id = %s
            """, (allocation_id,))

            # Update room status back to available
            cur.execute("""
                UPDATE rooms
                SET status = 'available'
                WHERE id = %s
            """, (room_id,))

        conn.commit()

def get_current_allocations():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT a.id, s.name, r.room_no, a.allocated_date
                FROM allocations a
                JOIN students s ON a.student_id = s.id
                JOIN rooms r ON a.room_id = r.id
                WHERE a.vacated_date IS NULL
            """)
            return cur.fetchall()