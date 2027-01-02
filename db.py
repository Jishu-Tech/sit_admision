
import os
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "sit"),
        port=int(os.getenv("DB_PORT", "3306")),
        charset="utf8mb4"
    )


if __name__ == "__main__":
    try:
        con = get_connection()
        print("MySQL Database Connected Successfully!")
        con.close()

    except mysql.connector.Error as e:
        print("Database Error:", e)
