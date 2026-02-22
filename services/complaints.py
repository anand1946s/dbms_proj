from db import get_connection


def add_complaint(student_id, description):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO complaints (student_id, description)
                VALUES (%s, %s)
                RETURNING id
            """, (student_id, description))

            complaint_id = cur.fetchone()[0]

        conn.commit()
        return complaint_id


def get_all_complaints():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT c.id, s.name, c.description, c.status, c.raised_on, c.resolved_on
                FROM complaints c
                JOIN students s ON c.student_id = s.id
                ORDER BY c.raised_on DESC
            """)
            return cur.fetchall()


def get_open_complaints():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT c.id, s.name, c.description, c.raised_on
                FROM complaints c
                JOIN students s ON c.student_id = s.id
                WHERE c.status = 'open'
                ORDER BY c.raised_on DESC
            """)
            return cur.fetchall()


def update_complaint_status(complaint_id, new_status):
    """
    new_status must be:
    'open', 'in_progress', 'resolved'
    """
    with get_connection() as conn:
        with conn.cursor() as cur:

            if new_status == "resolved":
                cur.execute("""
                    UPDATE complaints
                    SET status = %s,
                        resolved_on = NOW()
                    WHERE id = %s
                """, (new_status, complaint_id))
            else:
                cur.execute("""
                    UPDATE complaints
                    SET status = %s
                    WHERE id = %s
                """, (new_status, complaint_id))

        conn.commit()


def remove_complaint(complaint_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM complaints WHERE id = %s",
                (complaint_id,)
            )
        conn.commit()