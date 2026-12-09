import sqlite3
from pathlib import Path
from contextlib import closing

DB_PATH = Path(__file__).resolve().parent / "support.db"


def get_order_status(order_id: int):
    try:
        with closing(sqlite3.connect(DB_PATH)) as connection:
            connection.row_factory = sqlite3.Row
            cursor = connection.cursor()

            cursor.execute("""
                SELECT order_id, customer_id, product, status
                FROM orders
                WHERE order_id = ?
            """, (order_id,))

            order = cursor.fetchone()

            if order is None:
                return {
                    "status": "error",
                    "message": "Order not found"
                }

            return {
                "status": "success",
                "data": dict(order)
            }

    except sqlite3.Error:
        return {
            "status": "error",
            "message": "Database operation failed"
        }