from repository.dish_repository import *

class DishService:
    def __init__(self):
        self.repo = DishRepository()

    def get_dish_all(self):
        return self.repo.get_dish_all()

    def get_dish_by_id(self,dish_id):
        return self.repo.get_dish_by_id(dish_id)

    def get_dish_by_merchant_id(self,merchant_id):
        return self.repo.get_dish_by_merchant_id(merchant_id)

    def get_dish_by_classification_id(self,classification_id):
        return self.repo.get_dish_by_classification_id(classification_id)

    def gey_dish_by_name_like(self,name):
        return self.repo.get_dish_by_name_like(name)