from fastapi import APIRouter
from service.order_item_service import OrderItemService

router = APIRouter(prefix="/item")
order_item_service = OrderItemService()

@router.get("/item")
def get_order_info_by_id(item_id):
    return order_item_service.get_items_by_id(item_id)

@router.post("/item/order")
def get_order_info_by_order_id(order_id):
    return order_item_service.get_items_by_order_id(order_id)
