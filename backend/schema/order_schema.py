from pydantic import BaseModel


class AddOrderItem(BaseModel):
    user_id: int
    merchant_id: int
    dish_id: int


class SubOrderItem(BaseModel):
    user_id: int
    merchant_id: int
    dish_id: int

class GetOrderByUserIdAndMerchantId(BaseModel):
    user_id: int
    merchant_id: int

class SubmitOrder(BaseModel):
    order_id: int
