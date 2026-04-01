import sqlite3

def connect_db():
    """Connect to the database"""
    print("Database connected")
    return sqlite3.connect(":memory:")

def create_table(db):
    """Create a new table in the database"""
    cursor = db.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER, name TEXT)")
    db.commit()
    print("Table created")
