from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.db import get_db
from service.user_service import *

router = APIRouter(prefix="/user")
user_service = UserService()

@router.get("")
def get_user_all(db:Session = Depends(get_db)):
    return user_service.get_user_all(db)

@router.get("/{user_id}")
def get_user_by_code(user_id, db:Session = Depends(get_db)):
    return user_service.get_user_by_user_id(user_id,db)