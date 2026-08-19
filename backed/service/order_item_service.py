from repository.order_item_repository import OrderItemRepository


class OrderItemService:
    def __init__(self):
        self.repo = OrderItemRepository()

    def get_items_by_id(self,item_id):
        return self.repo.get_item_by_id(item_id)

    def get_items_by_order_id(self,order_id):
        return self.repo.get_items_by_order_id(order_id)