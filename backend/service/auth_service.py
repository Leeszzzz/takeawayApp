from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from core.security import verify_password, create_user_access_token, hash_password
from repository.merchant_repository import MerchantRepository
from repository.user_repository import UserRepository


class AuthService:

    def __init__(self):
        self.user_repo = UserRepository()
        self.merchant_repo = MerchantRepository()
        # self.rider_repo = RiderRepository()

    def login(self, req, db: Session):
        user = self.user_repo.get_user_by_phone(req.phone, db)
        if not user or not verify_password(req.password, user.password_hash):
            raise HTTPException(
                status.HTTP_401_UNAUTHORIZED, "手机号或密码错误"
            )
        return {
            "access_token": create_user_access_token(user.id),
            "token_type": "bearer",
            "user": user,
        }
