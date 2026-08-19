from fastapi import APIRouter
from service.merchant_service import *

router = APIRouter(prefix="/merchant")
merchant_service = MerchantService()

@router.get("")
def get_merchant_all():
    return merchant_service.get_merchant_all()

@router.get("/{merchant_id}")
def get_merchant_by_merchant_id(merchant_id):
    return merchant_service.get_merchant_by_merchant_id(merchant_id)