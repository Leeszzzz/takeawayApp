from fastapi import APIRouter
from service.classification_service import ClassificationService

router = APIRouter(prefix="/classification")
classification_service = ClassificationService()

@router.get("/classifications")
def get_classifications():
    return classification_service.get_classifications()
