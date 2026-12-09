import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "support.db"

with sqlite3.connect(DB_PATH) as connection:
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            product TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    orders = [
        (1041, 1, "CloudDesk Pro", "Delivered"),
        (1042, 2, "ReportMaster", "Out for delivery"),
        (1043, 3, "TaskFlow", "Pending"),
        (1044, 4, "SecureCloud", "Shipped"),
        (1045, 5, "InvoicePro", "Cancelled")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO orders
        (order_id, customer_id, product, status)
        VALUES (?, ?, ?, ?)
    """, orders)

    connection.commit()

    cursor.execute("SELECT COUNT(*) FROM orders")
    count = cursor.fetchone()[0]

print("SQLite database created successfully.")
print(f"Total orders: {count}")