from fastapi import APIRouter, Depends
from lark_oapi.api.attendance.v1 import UserOut
from sqlalchemy.orm import Session
from core.db import get_db
from core.deps import CurrentUser
from schema.user_schema import TokenOut, RegisterIn, LoginIn
from service.user_service import *

router = APIRouter(prefix="/user")
user_service = UserService()


@router.get("")
def get_user_all(db: Session = Depends(get_db)):
    return user_service.get_user_all(db)


@router.post("/register", response_model=UserOut)
def register(req: RegisterIn, db: Session = Depends(get_db)):
    return user_service.register(req, db)


@router.post("/login", response_model=TokenOut)
def login(req: LoginIn, db: Session = Depends(get_db)):
    return user_service.login(req, db)


@router.get("/me", response_model=UserOut)
def me(user_id: CurrentUser, db: Session = Depends(get_db)):
    user = user_service.get_user_by_user_id(user_id, db)
    if not user:
        raise HTTPException(404, "用户不存在")
    return user


@router.get("/{user_id}")
def get_user_by_code(user_id, db: Session = Depends(get_db)):
    return user_service.get_user_by_user_id(user_id, db)
