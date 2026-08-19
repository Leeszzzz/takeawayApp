from fastapi import APIRouter
from service.order_service import OrderService

router = APIRouter(prefix="/order")
order_service = OrderService()

@router.get("/user/{user_id}")
def get_order_by_user_id(user_id: int):
    return order_service.get_orders_user_id(user_id)

@router.get("/{order_id}/item")
def get_order_items_by_order_id(order_id: int):
    return order_service.get_items_by_order_id(order_id)

@router.get("/{order_id}")
def get_order_by_order_id(order_id: int):
    return order_service.get_order_by_order_id(order_id)

@router.get("/item/{item_id}")
def get_order_item_by_item_id(item_id: int):
    return order_service.get_items_by_item_id(item_id)
