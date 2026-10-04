from sqlalchemy.orm import Session

from repository.chat_repository import ChatRepository


class ChatService:
    def __init__(self):
        self.repo = ChatRepository()

    def get_chats_by_user_id(self, user_id, db: Session):
        return self.repo.get_chats_by_user_id(user_id, db)

    def create_chat(self, user_id, name, db: Session):
        return self.repo.create_chat(user_id, name, db)
