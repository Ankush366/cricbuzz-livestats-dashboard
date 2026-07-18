from database.connection import get_connection

conn = get_connection()

if conn:
    print("Connection Successful")
    conn.close()
else:
    print("Connection Failed")