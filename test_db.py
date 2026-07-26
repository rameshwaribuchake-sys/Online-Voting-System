import mysql.connector

try:
    print("Testing connection...")
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Rameshwari@01",
        database="online_voting",
        connection_timeout=5
    )
    print("Connected Successfully!")
except Exception as e:
    print("Error:", e)