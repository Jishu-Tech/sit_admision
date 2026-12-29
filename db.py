<<<<<<< HEAD
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="sit",
        port=3306,
        charset="utf8mb4"
    )


if __name__ == "__main__":
    try:
        con = get_connection()
        print("MySQL Database Connected Successfully!")
        con.close()

    except mysql.connector.Error as e:
=======
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="sit",
        port=3306,
        charset="utf8mb4"
    )


if __name__ == "__main__":
    try:
        con = get_connection()
        print("MySQL Database Connected Successfully!")
        con.close()

    except mysql.connector.Error as e:
>>>>>>> 6c3af72a33500b2ca46aa827b998825b63d4e3c6
        print("Database Error:", e)