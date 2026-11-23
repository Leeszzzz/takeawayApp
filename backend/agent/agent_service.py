from fastapi.responses import StreamingResponse
from langchain_core.messages import HumanMessage

from core.db import SessionLocal
from model.chat import Chat
from schema.agent_schema import UserContext
from service.dish_service import DishService
from service.order_service import OrderService

dish_service = DishService()
order_service = OrderService()


async def generate(agent, msg, user_id, chat_id):
    config = {
        "configurable": {
            "thread_id": str(chat_id)
        }
    }
    async for mode, data in agent.astream(
            {"messages": [HumanMessage(content=msg)]},
            stream_mode=["messages", "updates"],
            context=UserContext(user_id=user_id),
            config=config
    ):
        match mode:
            case "messages":
                chunk, meta = data
                # event类型为content也会返回工具返回后的消息，通过meta的langgraph_node字段过滤，工具节点为tools，模型节点为model
                if chunk.content and meta.get("langgraph_node") == "model":
                    # 正文内容
                    yield f"event:content\ndata: {chunk.content}\n\n"
                reasoning_content = chunk.additional_kwargs.get("reasoning_content", "")
                if reasoning_content:
                    # 思考内容
                    yield f"event:reasoning_content\ndata: {reasoning_content}\n\n"
            case "updates":
                for key, value in data.items():
                    for message in value["messages"]:
                        # 工具名称
                        if hasattr(message, "tool_calls") and message.tool_calls:
                            yield f"event:tool_calls\ndata: {message.tool_calls[0]['name']}\n\n"
                        # 工具返回内容 (暂弃)
                        # if message.type == "tool":
                        #     yield f"event:tool_return\ndata: {message.content}\n\n"


class AgentService:

    def send_message(self, agent, msg, user_id, chat_id):
        return StreamingResponse(
            generate(agent, msg, user_id, chat_id),
            media_type="text/event-stream",
        )

    def get_messages_by_chat_id(self, agent, chat_id, user_id):
        with SessionLocal() as db:
            chat = db.query(Chat).filter(
                Chat.id == chat_id,
                Chat.user_id == user_id
            ).first()
            if not chat:
                return None

        config = {
            "configurable": {
                "thread_id": str(chat_id)
            }
        }
        state = agent.get_state(config)
        messages = state[0].get("messages")
        chats = []
        if messages:
            for message in messages:
                match message.type:
                    case "human":
                        chats.append({
                            "type": "human",
                            "content": message.content
                        })
                    case "ai":
                        if message.additional_kwargs.get("reasoning_content"):
                            chats.append({
                                "type": "reasoning_content",
                                "content": message.additional_kwargs.get("reasoning_content")
                            })
                        chats.append({
                            "type": "content",
                            "content": message.content
                        })
                        if message.tool_calls:
                            for tool_call in message.tool_calls:
                                chats.append({
                                    "type": "tool_calls",
                                    "content": tool_call.get("name")
                                })
                    # 返回工具内容暂弃
                    # case "tool":
                    #     chats.append({
                    #         "type": "tool_return",
                    #         "content": message.content
                    #     })
        return chats
