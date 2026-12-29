import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


if __name__ == "__main__":
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        print("MySQL connected successfully!")

        cursor.execute("SELECT COUNT(*) FROM bengaluru_jobs")
        total_jobs = cursor.fetchone()[0]

        print(f"Total Bengaluru Jobs: {total_jobs}")

    except mysql.connector.Error as e:
        print(f"Database error: {e}")

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()