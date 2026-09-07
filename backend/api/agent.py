from fastapi import APIRouter, Request
from agent.agent_service import AgentService
from schema.agent_schema import SendMessage

router = APIRouter(prefix="/agent")
agent_service = AgentService()


@router.post("/chat")
def chat(request: Request, req: SendMessage):
    return agent_service.send_message(request.app.state.agent, req.msg, req.user_id)
