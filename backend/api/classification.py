from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.orm import Session
from core.db import get_db
from service.classification_service import ClassificationService

router = APIRouter(prefix="/classification")
classification_service = ClassificationService()

@router.get("")
def get_classifications(db:Session = Depends(get_db)):
    return classification_service.get_classifications(db)
