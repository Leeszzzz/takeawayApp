from sqlalchemy.orm import Session
from repository.order_info_repository import OrderInfoRepository
from repository.order_item_repository import OrderItemRepository


class OrderService:

    def __init__(self):
        self.order_info_repository = OrderInfoRepository()
        self.order_item_repository = OrderItemRepository()

    def get_orders_user_id(self, user_id, db: Session):
        return self.order_info_repository.get_order_infos_by_user_id(user_id, db)

    def get_order_ids_by_user_id(self, user_id, db: Session):
        return self.order_info_repository.get_order_ids_by_user_id(user_id, db)

    def get_order_by_user_id_and_merchant_id(self, user_id, merchant_id, db: Session):
        return self.order_info_repository.get_order_by_user_id_and_merchant_id(user_id, merchant_id, db)

    def get_order_by_user_id_and_order_id(self, user_id, order_id, db: Session):
        return self.order_info_repository.get_order_by_user_id_and_order_id(user_id, order_id, db)

    def get_order_by_order_id_and_user_id(self, order_id, user_id, db: Session):
        return self.order_info_repository.get_order_by_order_id_and_user_id(order_id, user_id, db)

    def get_item_by_item_id_and_user_id(self, item_id, user_id, db: Session):
        return self.order_item_repository.get_item_by_item_id_and_user_id(item_id, user_id, db)

    def get_items_by_order_id(self, order_id, user_id, db: Session):
        return self.order_item_repository.get_items_by_order_id_and_user_id(order_id, user_id, db)

    def add_item(self, user_id, merchant_id, dish_id, db: Session):
        # 根据user_id和merchant_id查询订单
        order = self.order_info_repository.get_order_by_user_id_and_merchant_id(user_id, merchant_id, db)
        # 未查到订单
        if not order:
            # 根据user_id和merchant_id新建订单
            new_order = self.order_info_repository.create_order(user_id, merchant_id, db)
            # 根据新建的订单的order_id和菜品的dish_id新建一个数量为0的订单中的菜品
            self.order_item_repository.create_item(new_order.id, dish_id, db)
            # 将上条创建的菜品数量加1，至此订单初始化完成。
            # 初始化结果：新订单中只有刚刚添加的菜品且数量为1
            self.order_item_repository.add_item(new_order.id, dish_id, db)
            # 获取此订单中所有菜品
            items = self.order_item_repository.get_items_by_order_id_and_user_id(new_order.id, user_id, db)
            # 返回此订单中所有菜品
            return items
        # 查到订单
        else:
            # 根据查询到的order_id和传入参数dish_id查询菜品
            item = self.order_item_repository.get_item_by_order_id_and_dish_id(order.id, dish_id, db)
            # 若无此物品，创建此菜品
            if not item:
                self.order_item_repository.create_item(order.id, dish_id, db)
            # 菜品数量+1
            self.order_item_repository.add_item(order.id, dish_id, db)
            # 根据订单的order_id查询此订单内所有菜品并返回
            return self.order_item_repository.get_items_by_order_id_and_user_id(order.id, user_id, db)

    def sub_item(self, user_id, merchant_id, dish_id, db: Session):
        order = self.order_info_repository.get_order_by_user_id_and_merchant_id(user_id, merchant_id, db)
        # 未查到订单
        if not order:
            return None
        # 查到订单
        else:
            self.order_item_repository.sub_item(order.id, dish_id, db)
            return self.order_item_repository.get_items_by_order_id_and_user_id(order.id, user_id, db)

    def submit_order(self, order_id, user_id, db: Session):
        return self.order_info_repository.submit_order(order_id, user_id, db)
