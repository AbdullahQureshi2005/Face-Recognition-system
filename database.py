"""SQL Server connection and database/table initialization."""
import mssql_python
from config import DB_SERVER, DB_USER, DB_PASSWORD, DB_NAME


def connect_database():
    """Connect to SQL Server and create the database and tables if they are missing."""
    if DB_USER:
        password = DB_PASSWORD.replace("}", "}}")
        login = f"UID={DB_USER};PWD={{{password}}};"
    else:
        login = "Trusted_Connection=yes;"
    db = mssql_python.connect(
        f"Server={DB_SERVER};Database=master;{login}"
        "Encrypt=yes;TrustServerCertificate=yes;",  
        autocommit=True,
    )
    cursor = db.cursor()
    cursor.execute(f"IF DB_ID('{DB_NAME}') IS NULL CREATE DATABASE {DB_NAME}")
    cursor.execute(f"USE {DB_NAME}")
    cursor.execute("""
        IF OBJECT_ID('users', 'U') IS NULL
        CREATE TABLE users (
            id INT IDENTITY(1,1) PRIMARY KEY,
            name NVARCHAR(100) NOT NULL,
            roll_no NVARCHAR(50) NOT NULL UNIQUE
        )""")
    # The UNIQUE key stops the same person being marked twice on one day.
    cursor.execute("""
        IF OBJECT_ID('attendance', 'U') IS NULL
        CREATE TABLE attendance (
            id INT IDENTITY(1,1) PRIMARY KEY,
            user_id INT NOT NULL,
            attendance_date DATE NOT NULL,
            attendance_time TIME(0) NOT NULL,
            UNIQUE (user_id, attendance_date),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )""")
    return db, cursor
