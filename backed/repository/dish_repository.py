from .db import get_db

class DishRepository:
    def __init__(self):
        self.db = get_db()

    def get_dish_all(self):
        sql = "SELECT * FROM dish"
        cursor = self.db.cursor()
        cursor.execute(sql)
        dishes = cursor.fetchall()
        return dishes

    def get_dish_by_id(self,dish_id):
        sql = "SELECT * FROM dish WHERE id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [dish_id])
        dish = cursor.fetchall()
        return dish

    def get_dish_by_merchant_id(self, merchant_id):
        sql = "SELECT * FROM dish WHERE merchant_id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [merchant_id])
        dishes = cursor.fetchall()
        return dishes

    def get_dish_by_classification_id(self, classification_id):
        sql = "SELECT * FROM dish WHERE classification_id = %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [classification_id])
        dishes = cursor.fetchall()
        return dishes

    def get_dish_by_name_like(self, name):
        sql = "SELECT * FROM dish WHERE name LIKE %s"
        cursor = self.db.cursor()
        cursor.execute(sql, [f"%{name}%"])
        dishes = cursor.fetchall()
        return dishes

    def get_dishes_random(self):
        sql = "SELECT * FROM dish ORDER BY RAND() LIMIT 20"
        cursor = self.db.cursor()
        cursor.execute(sql)
        dishes = cursor.fetchall()
        return dishes