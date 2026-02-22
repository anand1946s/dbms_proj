import psycopg


def get_connection():
    return psycopg.connect(
        host="localhost",
        dbname="hostel_db",
        user="postgres",
        password="1234",
        port=5432
    )

if __name__ == "__main__":
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
            print(cur.fetchone())