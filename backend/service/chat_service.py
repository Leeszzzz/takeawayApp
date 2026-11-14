from fastapi import HTTPException
from langchain_core.messages import HumanMessage
from sqlalchemy.orm import Session
from model.chat import Chat
from core.db import SessionLocal
from repository.chat_repository import ChatRepository


class ChatService:
    def __init__(self):
        self.repo = ChatRepository()

    def get_chats_by_user_id(self, user_id, db: Session):
        return self.repo.get_chats_by_user_id(user_id, db)

    def create_chat(self, user_id, name, db: Session):
        return self.repo.create_chat(user_id, name, db)

    def update_chat(self, chat_id, name, user_id, db: Session):
        return self.repo.update_chat_name(chat_id, name, user_id, db)

    def generate_and_update_chat_name(self, agent, llm, chat_id, user_id, db: Session):
        with SessionLocal() as session:
            chat = session.query(Chat).filter(
                Chat.id == chat_id,
                Chat.user_id == user_id
            ).first()
            if not chat:
                return None
        if chat_id == -1:
            return {"error": "错误对话id"}
        config = {
            "configurable": {
                "thread_id": chat_id
            }
        }
        state = agent.get_state(config)
        messages = state[0].get("messages")
        if messages:
            prompt = HumanMessage(content=
                                  """
                                  根据以下对话内容，生成一个简短的中文标题，要求：
                                  1. 长度在10个字左右（8-14字之间均可）
                                  2. 直接输出标题文字，不要任何格式标记（如 markdown、引号、书名号、加粗符号等）
                                  3. 不要加"标题："、"主题："等前缀
                                  4. 不要句号、问号等结尾标点
                                  5. 只输出标题本身，不要解释、不要换行、不要多余内容
                                  """
                                  )
            res = llm.invoke([*messages, prompt])
            name = res.content
            return self.repo.update_chat_name(chat_id, name, user_id, db)
        else:
            return {"error": "未找到对话资源"}

    def archive_chat(self, chat_id, user_id, db: Session):
        return self.repo.archive_chat(chat_id, user_id, db)
