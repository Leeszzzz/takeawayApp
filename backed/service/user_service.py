from repository.user_repository import *

class UserService:
    def __init__(self):
        self.repo= UserRepository()

    def get_user_all(self):
        return self.repo.get_all_users()

    def get_user_by_code(self,code):
        return self.repo.get_user_by_code(code)