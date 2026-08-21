from repository.dish_repository import DishRepository
from sqlalchemy.orm import Session

class DishService:
    def __init__(self):
        self.repo = DishRepository()

    def get_dish_all(self,db:Session):
        return self.repo.get_dish_all(db)

    def get_dish_by_id(self,dish_id):
        return self.repo.get_dish_by_id(dish_id)

    def get_dish_by_merchant_id(self,merchant_id):
        return self.repo.get_dish_by_merchant_id(merchant_id)

    def get_dish_by_classification_id(self,classification_id):
        return self.repo.get_dish_by_classification_id(classification_id)

    def gey_dish_by_name_like(self,name):
        return self.repo.get_dish_by_name_like(name)