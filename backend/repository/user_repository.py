from model.user import User

class UserRepository:

    def get_all_users(self,db):
        return db.query(User).all()

    def get_user_by_user_id(self,user_id,db):
        return db.query(User).filter(User.id == user_id).first()
