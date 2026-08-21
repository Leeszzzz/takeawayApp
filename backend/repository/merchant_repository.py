from core.db import get_db

class MerchantRepository:
    def __init__(self):
        self.db = get_db()

    def get_merchant_all(self):
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM merchant")
        merchants = cursor.fetchall()
        return merchants

    def get_merchant_by_merchant_id(self,merchant_id):
        sql = "SELECT * FROM merchant WHERE id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [merchant_id])
        merchant = cursor.fetchone()
        return merchant