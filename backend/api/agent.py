from fastapi import APIRouter, Request
from agent.agent_service import AgentService
from core.deps import CurrentUserId
from schema.agent_schema import SendMessage

router = APIRouter(prefix="/agent")
agent_service = AgentService()


@router.post("/chat")
def chat(request: Request, user_id: CurrentUserId, req: SendMessage):
    return agent_service.send_message(request.app.state.agent, req.msg, user_id, req.chat_id)


@router.get("/messages/{chat_id}")
def get_messages(request: Request, chat_id, user_id: CurrentUserId):
    return agent_service.get_messages_by_chat_id(request.app.state.agent, chat_id, user_id)
