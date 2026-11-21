from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.db import get_db
from core.deps import CurrentUserId
from service.order_service import OrderService
from schema.order_schema import *

router = APIRouter(prefix="/order")
order_service = OrderService()


@router.get("/user")
def get_order_by_user_id(user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.get_orders_by_user_id(user_id, db)


@router.get("/{order_id}/item")
def get_items_by_order_id(order_id: int, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.get_items_by_order_id(order_id, user_id, db)


@router.get("/{order_id}")
def get_order_by_order_id(order_id: int, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.get_order_by_order_id_and_user_id(order_id, user_id, db)


@router.get("/item/byItem/{item_id}")
def get_item_by_item_id(item_id: int, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.get_item_by_item_id_and_user_id(item_id, user_id, db)


@router.post("/order-by-user-merchant")
def get_order_by_user_id_and_merchant_id(req: GetOrderByMerchantId, user_id: CurrentUserId,
                                         db: Session = Depends(get_db)):
    return order_service.get_order_by_user_id_and_merchant_id(user_id, req.merchant_id, db)


@router.post("/item/add")
def add_order_item(req: AddOrderItem, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.add_item(user_id, req.merchant_id, req.dish_id, db)


@router.post("/item/sub")
def sub_order_item(req: SubOrderItem, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.sub_item(user_id, req.merchant_id, req.dish_id, db)


@router.post("/submit")
def submit_order(req: SubmitOrder, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.submit_order(req.order_id, user_id, db)

@router.post("/cancel")
def cancel_order(req: CancelOrder,user_id: CurrentUserId, db: Session = Depends(get_db)):
    return order_service.cancel_order(req.order_id, user_id, db)
