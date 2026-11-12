from model.user import User


class UserRepository:

    def get_all_users(self, db):
        return db.query(User).all()

    def get_user_by_user_id(self, user_id, db):
        return db.query(User).filter(User.id == user_id).first()

    def get_user_by_phone(self, phone, db):
        return db.query(User).filter(User.phone == phone).first()

    def create_user(self, phone, password_hash, name, code, address, db):
        user = User(
            phone=phone,
            password_hash=password_hash,
            name=name,
            code=code,
            address=address,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def update_user_info(self, user_id, name, address, phone, db):
        user = db.query(User).filter(User.id == user_id).first()
        user.name = name
        user.address = address
        user.phone = phone
        db.commit()
        db.refresh(user)
        return user

    def update_user_avatar(self, user_id, avatar, db):
        user = db.query(User).filter(User.id == user_id).first()
        user.avatar = avatar
        db.commit()
        db.refresh(user)
        return user
