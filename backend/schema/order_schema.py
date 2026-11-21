from pydantic import BaseModel


class AddOrderItem(BaseModel):
    merchant_id: int
    dish_id: int


class SubOrderItem(BaseModel):
    merchant_id: int
    dish_id: int

class GetOrderByMerchantId(BaseModel):
    merchant_id: int

class SubmitOrder(BaseModel):
    order_id: int

class CancelOrder(BaseModel):
    order_id: int
