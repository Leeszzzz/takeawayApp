from core.db import get_db

class UserRepository:
    def __init__(self):
        self.db = get_db()

    def get_all_users(self):
        sql = "SELECT code,name,address,phone,avatar FROM user"
        cursor = self.db.cursor()
        cursor.execute(sql)
        users = cursor.fetchall()
        return users

    def get_user_by_user_id(self,user_id):
        sql = "SELECT code,name,address,phone,avatar FROM user WHERE code = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [user_id])
        user = cursor.fetchone()
        return user
