import pyodbc
import sys

def get_db_connection(server=r'.\SQLEXPRESS', database='Northwind'):
    r"""
    Establishes a connection to the SQL Server database.
    
    Args:
        server (str): The server name. Defaults to '.\SQLEXPRESS'.
        database (str): The database name. Defaults to 'Northwind'.
        
    Returns:
        pyodbc.Connection: The connection object if successful, None otherwise.
    """
    # Drivers to try (from newest/specific to oldest/generic)
    drivers_to_try = [
        'ODBC Driver 18 for SQL Server',
        'ODBC Driver 17 for SQL Server',
        'SQL Server'
    ]
    
    available_drivers = pyodbc.drivers()
    driver = None
    
    for d in drivers_to_try:
        if d in available_drivers:
            driver = d
            break
    
    if not driver:
        print("Warning: No standard SQL Server driver found. Attempting with 'SQL Server'.")
        driver = 'SQL Server'

    print(f"Attempting connection with driver: {driver}")
    
    # Construct connection string
    conn_str = (
        f'DRIVER={{{driver}}};'
        f'SERVER={server};'
        f'DATABASE={database};'
        'Trusted_Connection=yes;'
        'TrustServerCertificate=yes;'
    )
    
    try:
        conn = pyodbc.connect(conn_str)
        print(f"Successfully connected to SQL Server ({server}/{database})")
        return conn
    except Exception as e:
        print(f"SQL Server connection error: {e}")
        return None
