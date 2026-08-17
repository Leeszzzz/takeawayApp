from .db import get_db

class MerchantRepository:
    def __init__(self):
        self.db = get_db()

    def get_merchant_all(self):
        cursor = self.db.cursor()
        cursor.execute("SELECT code,status,name,address,phone,avatar FROM merchant")
        merchants = cursor.fetchall()
        return merchants

    def get_merchant_by_code(self,code):
        sql = "SELECT code,status,name,address,phone,avatar FROM merchant WHERE code = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [code])
        merchant = cursor.fetchone()
        return merchant