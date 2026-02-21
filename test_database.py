import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()

def test_connection():
    """Test MySQL database connection"""

    # Get settings from environment variables
    host = os.getenv("mysqlIp", "localhost")
    database = os.getenv("mysqlDatabase", "")
    user = os.getenv("mysqlAccount", "root")
    password = os.getenv("mysqlPassword", "")

    print("=" * 50)
    print("Database Connection Test")
    print("=" * 50)
    print(f"Host: {host}")
    print(f"Database: {database}")
    print(f"User: {user}")
    print(f"Password: {'*' * len(password) if password else '(empty)'}")
    print("=" * 50)

    # Test 1: Connect to MySQL server (without specifying database)
    print("\n[Test 1] Connecting to MySQL server...")
    try:
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        if connection.is_connected():
            db_info = connection.server_info
            print(f"[OK] Connected to MySQL server")
            print(f"  MySQL version: {db_info}")

            # List all databases
            cursor = connection.cursor()
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            print(f"\n  Available databases:")
            for db in databases:
                print(f"    - {db[0]}")
            cursor.close()
            connection.close()

    except Error as e:
        print(f"[FAIL] Connection failed: {e}")
        return False

    # Test 2: Connect to specified database
    if database:
        print(f"\n[Test 2] Connecting to database '{database}'...")
        try:
            connection = mysql.connector.connect(
                host=host,
                database=database,
                user=user,
                password=password
            )
            if connection.is_connected():
                print(f"[OK] Connected to database '{database}'")

                # List all tables
                cursor = connection.cursor()
                cursor.execute("SHOW TABLES")
                tables = cursor.fetchall()
                if tables:
                    print(f"\n  Tables:")
                    for table in tables:
                        print(f"    - {table[0]}")
                else:
                    print(f"\n  (No tables in database)")
                cursor.close()
                connection.close()

        except Error as e:
            print(f"[FAIL] Connection failed: {e}")
            if "Unknown database" in str(e):
                print(f"\n  Hint: Database '{database}' does not exist")
                print(f"  Run in MySQL: CREATE DATABASE {database};")
            return False
    else:
        print("\n[Test 2] Skipped (no database name set)")

    print("\n" + "=" * 50)
    print("Test completed")
    print("=" * 50)
    return True

if __name__ == "__main__":
    test_connection()
