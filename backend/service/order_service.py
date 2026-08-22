from sqlalchemy.orm import Session
from repository.order_info_repository import OrderInfoRepository
from repository.order_item_repository import OrderItemRepository


class OrderService:

    def __init__(self):
        self.order_info_repository = OrderInfoRepository()
        self.order_item_repository = OrderItemRepository()

    def get_orders_user_id(self, user_id, db: Session):
        return self.order_info_repository.get_order_infos_by_user_id(user_id, db)

    def get_order_by_user_id_and_merchant_id(self, user_id, merchant_id,db: Session):
        return self.order_info_repository.get_order_by_user_id_and_merchant_id(user_id, merchant_id, db)

    def get_order_by_order_id(self, order_id, db: Session):
        return self.order_info_repository.get_order_info_by_id(order_id, db)

    def get_item_by_item_id(self, item_id, db: Session):
        return self.order_item_repository.get_item_by_id(item_id, db)

    def get_items_by_order_id(self, order_id, db: Session):
        return self.order_item_repository.get_items_by_order_id(order_id, db)

    def add_item(self, user_id, merchant_id, dish_id, db: Session):
        order = self.order_info_repository.get_order_by_user_id_and_merchant_id(user_id, merchant_id, db)
        # 未查到订单
        if not order:
            new_order = self.order_info_repository.create_order(user_id, merchant_id, db)
            self.order_item_repository.create_item(new_order.id, dish_id, db)
            self.order_item_repository.add_item(new_order.id, dish_id, db)
            items = self.order_item_repository.get_items_by_order_id(new_order.id, db)
            return items
        # 查到订单
        else:
            item = self.order_item_repository.get_item_by_order_id_and_dish_id(order.id,dish_id, db)
            # 无此物品
            if not item:
                self.order_item_repository.create_item(order.id, dish_id, db)
            self.order_item_repository.add_item(order.id, dish_id, db)
            return self.order_item_repository.get_items_by_order_id(order.id, db)

    def sub_item(self, user_id, merchant_id, dish_id, db: Session):
        order = self.order_info_repository.get_order_by_user_id_and_merchant_id(user_id, merchant_id, db)
        # 未查到订单
        if not order:
            return None
        # 查到订单
        else:
            self.order_item_repository.sub_item(order.id, dish_id, db)
            return self.order_item_repository.get_items_by_order_id(order.id, db)