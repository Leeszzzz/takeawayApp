from fastapi import APIRouter, Request
from fastapi.params import Depends
from requests import Session

from core.db import get_db
from core.deps import CurrentUserId
from schema.chat_schema import CreateChat, UpdateChat, GenerateAndUpdateChatName
from service.chat_service import ChatService

router = APIRouter(prefix="/chat")
chat_service = ChatService()


@router.get("")
def get_chat(user_id: CurrentUserId, db: Session = Depends(get_db)):
    return chat_service.get_chats_by_user_id(user_id, db)


@router.post("/create")
def create_chat(req: CreateChat, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return chat_service.create_chat(user_id, req.name, db)


@router.patch("/name")
def update_name(req: UpdateChat, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return chat_service.update_chat(req.chat_id, req.name, user_id, db)


@router.patch("/generate-and-update-name")
def generate_and_set_chat_name(request: Request, req: GenerateAndUpdateChatName, user_id: CurrentUserId,
                               db: Session = Depends(get_db)):
    agent = request.app.state.agent
    llm = request.app.state.llm
    return chat_service.generate_and_update_chat_name(agent, llm, req.chat_id, user_id, db)


@router.patch("/archive/{chat_id}")
def archive_chat(chat_id: int, user_id: CurrentUserId, db: Session = Depends(get_db)):
    return chat_service.archive_chat(chat_id, user_id, db)
