from fastapi import APIRouter ,Depends
from sqlalchemy.orm import Session
from core.db import get_db
from service.order_service import OrderService

router = APIRouter(prefix="/order")
order_service = OrderService()

@router.get("/user/{user_id}")
def get_order_by_user_id(user_id: int,db:Session = Depends(get_db())):
    return order_service.get_orders_user_id(user_id,db)

@router.get("/{order_id}/item")
def get_order_items_by_order_id(order_id: int,db:Session = Depends(get_db)):
    return order_service.get_items_by_order_id(order_id,db)

@router.get("/{order_id}")
def get_order_by_order_id(order_id: int,db:Session = Depends(get_db)):
    return order_service.get_order_by_order_id(order_id,db)

@router.get("/item/{item_id}")
def get_order_item_by_item_id(item_id: int,db:Session = Depends(get_db)):
    return order_service.get_items_by_item_id(item_id,db)
