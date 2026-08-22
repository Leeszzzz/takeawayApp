from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.db import get_db

from service.merchant_service import *

router = APIRouter(prefix="/merchant")
merchant_service = MerchantService()

@router.get("")
def get_merchant_all(db:Session = Depends(get_db)):
    return merchant_service.get_merchant_all(db)

@router.get("/{merchant_id}")
def get_merchant_by_merchant_id(merchant_id,db:Session = Depends(get_db)):
    return merchant_service.get_merchant_by_merchant_id(merchant_id,db)