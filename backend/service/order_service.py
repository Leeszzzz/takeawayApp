from sqlalchemy.orm import Session

from repository.order_info_repository import OrderInfoRepository
from repository.order_item_repository import OrderItemRepository

class OrderService:

    def __init__(self):
        self.order_info_repository = OrderInfoRepository()
        self.order_item_repository = OrderItemRepository()

    def get_orders_user_id(self, user_id,db:Session):
        return self.order_info_repository.get_order_infos_by_user_id(user_id,db)

    def get_order_by_order_id(self, order_id,db:Session):
        return self.order_info_repository.get_order_info_by_id(order_id,db)

    def get_items_by_item_id(self,item_id,db:Session):
        return self.order_item_repository.get_item_by_id(item_id,db)

    def get_items_by_order_id(self,order_id,db:Session):
        return self.order_item_repository.get_items_by_order_id(order_id,db)