import mysql.connector

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="asfILTHI214",
            database="ideators"
        )
        return connection
    except mysql.connector.Error as err:
        print("Database connection failed:", err)
        return None
if __name__ == "__main__":
    conn = get_db_connection()

    if conn:
        print("✅ Database connected successfully")
        conn.close()
    else:
        print("❌ Database connection failed")