from db import get_connection


def add_room(room_no, floor, room_type, capacity, status="available"):
    """
    room_type must be: 'single', 'double', 'triple'
    status must be: 'available', 'full', 'maintenance'
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO rooms (room_no, floor, type, capacity, status)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id
            """, (room_no, floor, room_type, capacity, status))
            room_id = cur.fetchone()[0]
        conn.commit()
        return room_id


def get_all_rooms():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM rooms")
            return cur.fetchall()


def get_room_by_id(room_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM rooms WHERE id = %s",
                (room_id,)
            )
            return cur.fetchone()


def update_room_status(room_id, new_status):
    """
    new_status must be:
    'available', 'full', 'maintenance'
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE rooms SET status = %s WHERE id = %s",
                (new_status, room_id)
            )
        conn.commit()


def remove_room(room_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM rooms WHERE id = %s",
                (room_id,)
            )
        conn.commit()