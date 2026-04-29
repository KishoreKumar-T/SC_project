import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

db_url = os.environ.get('DATABASE_URL', 'mysql+pymysql://root:password@localhost/academic_eval')
print(f"Connecting to: {db_url}")

# Extract components from URL
# Example: mysql+pymysql://root:kiki@localhost/academic_eval
try:
    # Basic parsing for mysql+pymysql://user:pass@host/db
    parts = db_url.split('://')[1]
    credentials, rest = parts.split('@')
    user, password = credentials.split(':')
    host_db = rest.split('/')
    host = host_db[0]
    db_name = host_db[1]

    # Connect without DB first
    connection = pymysql.connect(
        host=host,
        user=user,
        password=password
    )
    print("Successfully connected to MySQL server!")
    
    with connection.cursor() as cursor:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        print(f"Database '{db_name}' ensured.")
    
    connection.close()
except Exception as e:
    print(f"Failed to connect or create database: {e}")
