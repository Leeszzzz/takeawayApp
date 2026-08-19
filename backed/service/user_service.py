from repository.user_repository import *

class UserService:
    def __init__(self):
        self.repo= UserRepository()

    def get_user_all(self):
        return self.repo.get_all_users()

    def get_user_by_user_id(self,user_id):
        return self.repo.get_user_by_user_id(user_id)