import time

from model.order_info import OrderInfo


class OrderInfoRepository:

    def get_order_infos_by_user_id(self, user_id, db):
        return db.query(OrderInfo).filter(OrderInfo.user_id == user_id).all()

    def get_order_ids_by_user_id(self, user_id, db):
        return db.query(OrderInfo.id).filter(OrderInfo.user_id == user_id).all()

    def get_order_by_order_id_and_user_id(self, order_id, user_id, db):
        return db.query(OrderInfo).filter(
            OrderInfo.id == order_id,
            OrderInfo.user_id == user_id,
        ).first()

    def get_order_by_user_id_and_merchant_id(self, user_id, merchant_id, db):
        order = db.query(OrderInfo).filter(
            OrderInfo.user_id == user_id,
            OrderInfo.merchant_id == merchant_id,
            OrderInfo.status == 1
        ).first()
        return order

    def get_order_by_user_id_and_order_id(self, user_id, order_id, db):
        order = db.query(OrderInfo).filter(
            OrderInfo.user_id == user_id,
            OrderInfo.id == order_id
        ).first()
        return order

    def create_order(self, user_id, merchant_id, db):
        order = OrderInfo(
            user_id=user_id,
            merchant_id=merchant_id,
            status=1,
            create_time=int(time.time())
        )
        db.add(order)
        db.commit()
        db.refresh(order)
        return order

    def submit_order(self, order_id, user_id, db):
        order = db.query(OrderInfo).filter(
            OrderInfo.id == order_id,
            OrderInfo.user_id == user_id,
            OrderInfo.status == 1
        ).first()
        if order:
            order.status = 2
            order.submit_time = int(time.time())
            db.commit()
            db.refresh(order)
        return order

    def cancel_order(self, order_id, user_id, db):
        order = db.query(OrderInfo).filter(
            OrderInfo.id == order_id,
            OrderInfo.user_id == user_id,
            OrderInfo.status == 1
        ).first()
        if order:
            order.status = 0
            db.commit()
            db.refresh(order)
        return order
