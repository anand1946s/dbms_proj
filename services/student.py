from db import get_connection


def add_student(name, dept, year, phone):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO students (name, dept, year, phone)
                VALUES (%s, %s, %s, %s)
            """, (name, dept, year, phone))
        conn.commit()


def remove_student(student_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM students WHERE id = %s",
                (student_id,)
            )
        conn.commit()


def get_all_students():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM students")
            return cur.fetchall()