from model.merchant import Merchant

class MerchantRepository:

    def get_merchant_all(self,db):
        return db.query(Merchant).all()

    def get_merchant_by_merchant_id(self,merchant_id,db):
        return db.query(Merchant).filter(Merchant.id == merchant_id).first()