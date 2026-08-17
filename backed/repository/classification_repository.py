from .db import get_db

class ClassificationRepository:
    def __init__(self):
        self.db = get_db()

    def get_classifications(self):
        cursor = self.db.cursor()
        sql = "SELECT * FROM classification"
        cursor.execute(sql)
        classifications = cursor.fetchall()
        return classifications