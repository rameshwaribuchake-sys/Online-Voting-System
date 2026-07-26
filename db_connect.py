print("db_connect file loaded")

import mysql.connector

def connect_db():
    print("Inside connect_db()")
    try:
        print("Trying to connect...")

        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="Rameshwari@01",
            database="online_voting",
            port=3306,
            use_pure=True,                 # 🔥 Important
            connection_timeout=5
        )

        print("Database Connected Successfully!")
        return conn

    except Exception as e:
        print("Database Connection Error:", e)
        return None