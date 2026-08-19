from fastapi import APIRouter, Form
from service.user_service import *

router = APIRouter(prefix="/user")
user_service = UserService()

@router.get("")
def get_user_all():
    return user_service.get_user_all()

@router.get("/{user_id}")
def get_user_by_code(user_id):
    return user_service.get_user_by_user_id(user_id)