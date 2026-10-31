from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from core.security import hash_password, verify_password, create_access_token
from repository.user_repository import *


class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def get_user_all(self, db: Session):
        return self.repo.get_all_users(db)

    def get_user_by_user_id(self, user_id, db: Session):
        return self.repo.get_user_by_user_id(user_id, db)

    def register(self, req, db: Session):
        if self.repo.get_user_by_phone(req.phone, db):
            raise HTTPException(status.HTTP_400_BAD_REQUEST, "该手机号已注册")

        user = self.repo.create_user(
            phone=req.phone,
            password_hash=hash_password(req.password),
            name=req.name,
            code=req.phone[-5:],
            address=req.address,
            db=db,
        )
        return user

    def login(self, req, db: Session):
        user = self.repo.get_user_by_phone(req.phone, db)
        if not user or not verify_password(req.password, user.password_hash):
            raise HTTPException(
                status.HTTP_401_UNAUTHORIZED, "手机号或密码错误"
            )
        return {
            "access_token": create_access_token(user.id),
            "token_type": "bearer",
            "user": user,
        }

    def update_user_info(self, user_id, name, address, phone, db):
        return self.repo.update_user_info(user_id, name, address, phone, db)
