from fastapi import APIRouter
from service.merchant_service import *

router = APIRouter(prefix="/merchant")
merchant_service = MerchantService()

@router.get("")
def get_merchant_all():
    return merchant_service.get_merchant_all()

@router.get("/code")
def get_merchant_by_code(code):
    return merchant_service.get_merchant_by_code(code)