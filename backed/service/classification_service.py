from repository.classification_repository import *

class ClassificationService:

    def __init__(self):
        self.repo = ClassificationRepository()

    def get_classifications(self):
        return self.repo.get_classifications()