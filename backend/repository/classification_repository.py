from sqlalchemy.orm import Session
from model.classification import Classification

class ClassificationRepository:

    def get_classifications(self,db:Session):
        return db.query(Classification).all()
