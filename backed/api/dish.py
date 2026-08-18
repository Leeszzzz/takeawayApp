from service.dish_service import *

from fastapi import APIRouter

router = APIRouter(prefix="/dish")
dish_service = DishService()

@router.get("")
def get_dish_all():
    return dish_service.get_dish_all()

@router.get("/dish_info")
def get_dish_by_id(dish_id):
    return dish_service.get_dish_by_id(dish_id)

@router.post("/merchant_code")
def get_dish_by_merchant_code(merchant_code):
    return dish_service.get_dish_by_merchant_id(merchant_code)

