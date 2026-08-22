from model.order_info import OrderInfo

class OrderInfoRepository:

    def get_order_infos_by_user_id(self, user_id,db):
        return db.query(OrderInfo).filter(OrderInfo.user_id == user_id).all()

    def get_order_info_by_id(self, order_id,db):
        return db.query(OrderInfo).filter(OrderInfo.id == order_id).first()