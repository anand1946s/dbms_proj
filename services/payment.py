from db import get_connection


def add_payment(student_id, amount, fee_type, month, receipt_no):
    """
    fee_type must be: 'room', 'mess', 'other'
    receipt_no must be unique
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO payments (student_id, amount, fee_type, month, receipt_no)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id
            """, (student_id, amount, fee_type, month, receipt_no))

            payment_id = cur.fetchone()[0]

        conn.commit()
        return payment_id


def get_all_payments():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT p.id, s.name, p.amount, p.fee_type, p.month, p.paid_on
                FROM payments p
                JOIN students s ON p.student_id = s.id
                ORDER BY p.paid_on DESC
            """)
            return cur.fetchall()


def get_payments_by_student(student_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, amount, fee_type, month, paid_on
                FROM payments
                WHERE student_id = %s
                ORDER BY paid_on DESC
            """, (student_id,))
            return cur.fetchall()


def remove_payment(payment_id):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "DELETE FROM payments WHERE id = %s",
                (payment_id,)
            )
        conn.commit()