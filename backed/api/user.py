from fastapi import APIRouter, Form
from service.user_service import *

router = APIRouter(prefix="/user")
user_service = UserService()

@router.get("")
def get_user_all():
    return user_service.get_user_all()

@router.get("/code")
def get_user_by_code(code):
    return user_service.get_user_by_code(code)