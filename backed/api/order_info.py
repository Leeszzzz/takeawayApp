from fastapi import APIRouter
from service.order_info_service import OrderInfoService

router = APIRouter(prefix="order_info")
order_info_service = OrderInfoService()

@router.get("/infos_from_user")
def get_order_info_by_user_id(user_id):
    order_info_service.get_order_infos_by_user_id(user_id)

@router.get("/info")
def get_order_info_by_id(order_id):
    order_info_service.get_order_info_by_id(order_id)