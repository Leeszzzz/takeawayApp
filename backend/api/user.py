from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from core.db import get_db
from core.deps import CurrentUserId
from schema.user_schema import UserOut, RegisterIn, LoginIn, LoginOut, UserInfo
from service.user_service import *

router = APIRouter(prefix="/user")
user_service = UserService()


@router.get("")
def get_user_all(db: Session = Depends(get_db)):
    return user_service.get_user_all(db)


@router.post("/register", response_model=UserOut)
def register(req: RegisterIn, db: Session = Depends(get_db)):
    return user_service.register(req, db)


@router.post("/login", response_model=LoginOut)
def login(req: LoginIn, db: Session = Depends(get_db)):
    return user_service.login(req, db)


@router.get("/me", response_model=UserOut)
def me(user_id: CurrentUserId, db: Session = Depends(get_db)):
    user = user_service.get_user_by_user_id(user_id, db)
    if not user:
        raise HTTPException(404, "用户不存在")
    return user


@router.patch("/update-info", response_model=UserOut)
def update_info(req: UserInfo, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return user_service.update_user_info(user_id, req.name, req.address, req.phone, db)


@router.post("/upload-avatar", response_model=UserOut)
async def upload_avatar(user_id: CurrentUserId, file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    content_type = file.content_type
    return user_service.upload_avatar(user_id, content, content_type, db)
