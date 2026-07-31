import sqlite3

class Database:

    def __init__(self):
        self.connection = sqlite3.connect("database/inventory.db")
        self.cursor = self.connection.cursor()

        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            quantity INTEGER,
            price REAL,
            supplier TEXT
        )
        """)

        self.connection.commit()