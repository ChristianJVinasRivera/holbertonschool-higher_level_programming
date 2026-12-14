#!/usr/bin/env python3
"""Extend the /products route with a read-only SQLite source."""
import sqlite3
from contextlib import closing
from task_03_files import ROOT, product_app

DATABASE = ROOT / 'products.db'


def create_database():
    """Seed the supplied sample products without replacing existing rows."""
    with closing(sqlite3.connect(DATABASE)) as db:
        with db:
            db.execute("""CREATE TABLE IF NOT EXISTS Products (
                id INTEGER PRIMARY KEY, name TEXT NOT NULL,
                category TEXT NOT NULL, price REAL NOT NULL)""")
            db.executemany(
                'INSERT OR IGNORE INTO Products (id, name, category, price) '
                'VALUES (?, ?, ?, ?)',
                [(1, 'Laptop', 'Electronics', 799.99),
                 (2, 'Coffee Mug', 'Home Goods', 15.99)])


def read_sql():
    """Read the catalog without creating a missing file."""
    try:
        with closing(sqlite3.connect(DATABASE.as_uri() + '?mode=ro',
                                     uri=True)) as db:
            db.row_factory = sqlite3.Row
            return [dict(row) for row in db.execute(
                'SELECT id, name, category, price FROM Products ORDER BY id')]
    except sqlite3.Error as error:
        raise OSError('Database error') from error


if not DATABASE.exists():
    create_database()

app = product_app(read_sql)

if __name__ == '__main__':
    app.run(port=5000)
