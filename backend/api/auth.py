from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.db import get_db
from schema.user_schema import LoginIn, LoginOut, RegisterIn, UserOut
from service.auth_service import AuthService

router = APIRouter(prefix="/auth")
auth_service = AuthService()

@router.post("/login", response_model=LoginOut)
def login(req: LoginIn, db: Session = Depends(get_db)):
    # 统一认证
    return auth_service.login(req, db)