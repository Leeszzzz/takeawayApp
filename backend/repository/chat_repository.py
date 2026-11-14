from sqlalchemy.orm import Session
from model.chat import Chat


class ChatRepository:

    def get_chats_by_user_id(self, user_id, db: Session):
        return db.query(Chat).filter(
            Chat.user_id == user_id,
            Chat.archived == 0
        ).all()

    def create_chat(self, user_id, name, db: Session):
        chat = Chat(
            user_id=user_id,
            name=name,
            archived=0
        )
        db.add(chat)
        db.commit()
        db.refresh(chat)
        return chat

    def update_chat_name(self, chat_id, name, user_id, db: Session):
        chat = db.query(Chat).filter(
            Chat.id == chat_id,
            Chat.user_id == user_id
        ).first()
        chat.name = name
        chat.count = chat.count + 1
        db.commit()
        db.refresh(chat)
        return chat

    def archive_chat(self, chat_id, user_id, db: Session):
        chat = db.query(Chat).filter(
            Chat.id == chat_id,
            Chat.user_id == user_id
        ).first()
        chat.archived = 1
        db.commit()
        db.refresh(chat)
        return chat
