from core.db import get_db

class OrderItemRepository:
    def __init__(self):
        self.db = get_db()

    def get_item_by_id(self, item_id):
        sql = "SELECT * FROM order_item WHERE id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [item_id])
        item = cursor.fetchone()
        return item

    def get_items_by_order_id(self, order_id):
        sql = "SELECT * FROM order_item WHERE order_id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [order_id])
        items = cursor.fetchall()
        return items
