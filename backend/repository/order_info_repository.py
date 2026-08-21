from core.db import get_db

class OrderInfoRepository:
    def __init__(self):
        self.db = get_db()

    def get_order_infos_by_user_id(self, user_id):
        sql = "select * from order_info where user_id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [user_id])
        order_infos = cursor.fetchall()
        return order_infos

    def get_order_info_by_id(self, order_id):
        sql = "select * from order_info where id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [order_id])
        order_info = cursor.fetchone()
        return order_info