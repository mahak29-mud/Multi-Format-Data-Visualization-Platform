import mysql.connector
from mysql.connector import Error

# Database configuration
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "1234", 
    "database": "salesdb"
}


def get_connection():
    """
    Create and return a MySQL database connection
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            print("✅ Connected to MySQL Database")
            return conn
    except Error as e:
        print("❌ Error while connecting to MySQL:", e)
        return None


def close_connection(conn):
    """
    Safely close the database connection
    """
    if conn and conn.is_connected():
        conn.close()
        print("🔒 MySQL connection closed")