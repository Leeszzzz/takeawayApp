from repository.order_info_repository import OrderInfoRepository

class OrderInfoService:
    def __init__(self):
        self.repo = OrderInfoRepository()

    def get_order_infos_by_user_id(self,user_id):
        return self.repo.get_order_infos_by_user_id(user_id)

    def get_order_info_by_id(self,id):
        return self.repo.get_order_info_by_id(id)