from repository.classification_repository import ClassificationRepository
from sqlalchemy.orm import Session

class ClassificationService:

    def __init__(self):
        self.repo = ClassificationRepository()

    def get_classifications(self,db:Session):
        return self.repo.get_classifications(db)