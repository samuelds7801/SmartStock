import sqlite3
from pathlib import Path


class Database:
    def __init__(self):
        # Creates a safe path to:
        # SmartStock/database/inventory.db
        project_folder = Path(__file__).resolve().parent
        database_folder = project_folder / "database"
        database_folder.mkdir(exist_ok=True)

        self.database_path = database_folder / "inventory.db"

        self.create_table()

    def connect(self):
        return sqlite3.connect(self.database_path)

    def create_table(self):
        with self.connect() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    price REAL NOT NULL
                )
            """)

            connection.commit()

    def add_product(self, name, category, quantity, price):
        with self.connect() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO products (
                    name,
                    category,
                    quantity,
                    price
                )
                VALUES (?, ?, ?, ?)
            """, (
                name,
                category,
                quantity,
                price
            ))

            connection.commit()

    def get_all_products(self):
        with self.connect() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT id, name, category, quantity, price
                FROM products
                ORDER BY id DESC
            """)

            return cursor.fetchall()

    def search_products(self, keyword):
        with self.connect() as connection:
            cursor = connection.cursor()

            search_value = f"%{keyword}%"

            cursor.execute("""
                SELECT id, name, category, quantity, price
                FROM products
                WHERE name LIKE ?
                   OR category LIKE ?
                ORDER BY id DESC
            """, (
                search_value,
                search_value
            ))

            return cursor.fetchall()

    def update_product(
        self,
        product_id,
        name,
        category,
        quantity,
        price
    ):
        with self.connect() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE products
                SET name = ?,
                    category = ?,
                    quantity = ?,
                    price = ?
                WHERE id = ?
            """, (
                name,
                category,
                quantity,
                price,
                product_id
            ))

            connection.commit()

    def delete_product(self, product_id):
        with self.connect() as connection:
            cursor = connection.cursor()

            cursor.execute("""
                DELETE FROM products
                WHERE id = ?
            """, (product_id,))

            connection.commit()