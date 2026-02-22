from db import get_connection


def add_staff(name, role, email):
    """
    role must be 'admin' or 'warden'
    email must be unique
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO staff (name, role, email)
                VALUES (%s, %s, %s)
                RETURNING id
            """, (name, role, email))
            staff_id = cur.fetchone()[0]
        conn.commit()
        return staff_id


def get_all_staff():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM staff")
            return cur.fetchall()


def get_staff_by_id(staff_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM staff WHERE id = %s",
                (staff_id,)
            )
            return cur.fetchone()


def remove_staff(staff_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM staff WHERE id = %s",
                (staff_id,)
            )
        conn.commit()