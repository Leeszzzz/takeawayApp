from sqlalchemy.orm import Session

from repository.user_repository import *

class UserService:
    def __init__(self):
        self.repo= UserRepository()

    def get_user_all(self,db:Session):
        return self.repo.get_all_users(db)

    def get_user_by_user_id(self,user_id,db:Session):
        return self.repo.get_user_by_user_id(user_id,db)