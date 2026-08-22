from model.order_item import OrderItem

class OrderItemRepository:

    def get_item_by_id(self, item_id,db):
        return db.query(OrderItem).filter(OrderItem.id == item_id).first()

    def get_items_by_order_id(self, order_id,db):
        return db.query(OrderItem).filter(OrderItem.order_id == order_id).all()
