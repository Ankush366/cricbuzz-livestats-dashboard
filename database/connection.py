import mysql.connector

def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rohan@123",
            database="cricbuzz_db"
        )
        return conn
    except mysql.connector.Error as err:
        print("Database Error:", err)
        return None