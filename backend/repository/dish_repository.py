from sqlalchemy.orm import Session
from model.dish import Dish

class DishRepository:

    def get_dish_all(self,db:Session):
        return db.query(Dish).all()

    def get_dish_by_id(self,dish_id,db):
        return db.query(Dish).filter(Dish.id == dish_id).first()

    def get_dish_by_merchant_id(self, merchant_id,db):
        return db.query(Dish).filter(Dish.merchant_id == merchant_id).all()

    def get_dish_by_classification_id(self, classification_id,db):
        return db.query(Dish).filter(Dish.classification_id == classification_id).all()

    def get_dish_by_name_like(self, name ,db):
        return db.query(Dish).filter(Dish.name.contains(name)).all()

    def get_dishes_random(self,db):
        return db.query(Dish).all()