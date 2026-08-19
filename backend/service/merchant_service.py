from repository.merchant_repository import *

class MerchantService:
    def __init__(self):
        self.repo = MerchantRepository()

    def get_merchant_all(self):
        return self.repo.get_merchant_all()

    def get_merchant_by_merchant_id(self,merchant_id):
        return self.repo.get_merchant_by_merchant_id(merchant_id)