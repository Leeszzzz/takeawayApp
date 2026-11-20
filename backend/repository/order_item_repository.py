from model.dish import Dish
from model.order_info import OrderInfo
from model.order_item import OrderItem


class OrderItemRepository:

    def get_item_by_item_id_and_user_id(self, item_id, user_id, db):
        return (db.query(OrderItem)
                .join(OrderInfo, OrderInfo.id == OrderItem.order_id)
                .filter(
            OrderInfo.user_id == user_id,
            OrderItem.id == item_id,
        ).first())

    def get_items_by_order_id_and_user_id(self, order_id, user_id, db):
        return (db.query(OrderItem)
                .join(OrderInfo, OrderInfo.id == OrderItem.order_id)
                .filter(
            OrderInfo.user_id == user_id,
            OrderItem.order_id == order_id,
            OrderItem.number > 0
        ).all())

    def get_item_by_order_id_and_dish_id(self, order_id, dish_id, db):
        return db.query(OrderItem).filter(
            OrderItem.order_id == order_id,
            OrderItem.dish_id == dish_id
        ).first()

    def get_items_by_order_ids(self, order_ids, db):
        return db.query(OrderItem).filter(
            OrderItem.order_id.in_(order_ids)
        ).all()

    def create_item(self, order_id, dish_id, db):
        dish = db.query(Dish).filter(Dish.id == dish_id).first()
        if not dish:
            return None

        order = OrderItem(
            order_id=order_id,
            dish_id=dish.id,
            dish_name=dish.name,
            dish_price=dish.price,
            number=0
        )
        db.add(order)
        db.commit()
        db.refresh(order)
        return order

    def add_item(self, order_id, dish_id, db):
        order = db.query(OrderInfo).filter(OrderInfo.id == order_id).first()
        item = db.query(OrderItem).filter(
            OrderItem.order_id == order_id,
            OrderItem.dish_id == dish_id
        ).first()
        if not item:
            return None
        item.number = item.number + 1
        order.price_sum = order.price_sum + item.dish_price
        db.commit()
        db.refresh(item)
        return item

    def sub_item(self, order_id, dish_id, db):
        order = db.query(OrderInfo).filter(OrderInfo.id == order_id).first()
        item = db.query(OrderItem).filter(
            OrderItem.order_id == order_id,
            OrderItem.dish_id == dish_id
        ).first()
        if not item:
            return None
        if item.number > 0:
            item.number = item.number - 1
            order.price_sum = order.price_sum - item.dish_price
            db.commit()
            db.refresh(item)
            return item
        else:
            return None
