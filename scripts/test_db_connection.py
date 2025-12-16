
import sys
import os

# Add the current directory to sys.path to ensure we can import db_utils
# This is needed if the script is run from the root directory or adjacent directories depending on how PYTHONPATH is set
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

from db_utils import get_db_connection

def test_connection():
    print("Testing connection to SQL Server...")
    
    conn = get_db_connection()
    
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT @@VERSION")
            row = cursor.fetchone()
            print(f"Server Version: {row[0]}")
            
            # Check for some tables
            cursor.execute("SELECT COUNT(*) FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_TYPE = 'BASE TABLE'")
            count = cursor.fetchone()[0]
            print(f"Number of tables in Northwind: {count}")
            
            conn.close()
            return True
        except Exception as e:
            print(f" [X] Error during query execution: {e}")
            return False
    else:
        print(" [X] Connection test failed.")
        return False

if __name__ == "__main__":
    test_connection()

