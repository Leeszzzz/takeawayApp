from fastapi.params import Depends

from core.db import get_db
from service.dish_service import DishService
from fastapi import APIRouter
from sqlalchemy.orm import Session

router = APIRouter(prefix="/dish")
dish_service = DishService()

@router.get("")
def get_dish_all(db:Session = Depends(get_db)):
    return dish_service.get_dish_all(db)

@router.get("/like")
def get_dish_by_name_like(name,db:Session = Depends(get_db)):
    return dish_service.get_dish_by_name_like(name,db)

@router.get("/{dish_id}")
def get_dish_by_dish_id(dish_id,db:Session = Depends(get_db)):
    return dish_service.get_dish_by_id(dish_id,db)

@router.get("/merchant/{merchant_id}")
def get_dish_by_merchant_id(merchant_id,db:Session = Depends(get_db)):
    return dish_service.get_dish_by_merchant_id(merchant_id,db)

@router.get("/classification/{classification_id}")
def get_dish_by_classification_id(classification_id,db:Session = Depends(get_db)):
    return dish_service.get_dish_by_classification_id(classification_id,db)

