from fastapi import APIRouter
from agent.agent_service import AgentService
from schema.agent_schema import SendMessage

router = APIRouter(prefix="/agent")
agent_service = AgentService()


@router.post("/chat")
def chat(req:SendMessage):
    return agent_service.send_message(req.msg,req.user_id)
