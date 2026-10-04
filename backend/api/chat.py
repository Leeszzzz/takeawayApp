from fastapi import APIRouter
from fastapi.params import Depends
from requests import Session

from core.db import get_db
from schema.chat_schema import CreateChat
from service.chat_service import ChatService

router = APIRouter(prefix="/chat")
chat_service = ChatService()


@router.get("")
def get_chat(user_id, db: Session = Depends(get_db)):
    return chat_service.get_chats_by_user_id(user_id, db)


@router.post("/create")
def create_chat(req: CreateChat, db: Session = Depends(get_db)):
    return chat_service.create_chat(req.user_id, req.name, db)
