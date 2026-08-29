from fastapi.responses import StreamingResponse
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from core.db import get_db
from service.dish_service import DishService

dish_service = DishService()


@tool
def query_dish():
    """查询所有菜品"""
    db = next(get_db())
    try:
        dishes = dish_service.get_dish_all(db)
        return ",".join([f"{d.name}({d.price}元)" for d in dishes])
    finally:
        db.close()


llm = init_chat_model("deepseek:deepseek-v4-flash")
agent = create_agent(
    model=llm,
    tools=[query_dish],
    system_prompt="你是一个乐于助人的助手，擅长使用工具解决问题，一般使用中文对话"
)


async def generate(msg):
    async for mode, data in agent.astream(
            {"messages": [HumanMessage(content=msg)]},
            stream_mode=["messages", "updates"]
    ):
        match mode:
            case "messages":
                chunk, meta = data
                # event类型为content也会返回工具返回后的消息，通过meta的langgraph_node字段过滤，工具节点为tools，模型节点为model
                if chunk.content and meta.get("langgraph_node") == "model":
                    yield f"event:content\ndata:{chunk.content}\n\n"
                reasoning_content = chunk.additional_kwargs.get("reasoning_content", "")
                if reasoning_content:
                    yield f"event:reasoning_content\ndata:{reasoning_content}\n\n"
            case "updates":
                for key, value in data.items():
                    for message in value["messages"]:
                        if hasattr(message, "tool_calls") and message.tool_calls:
                            yield f"event:tool_calls\ndata:{message.tool_calls[0]["name"]}\n\n"
                        if message.type == "tool":
                            yield f"event:tool_return\ndata:{message.content}\n\n"


class AgentService:

    def send_message(self, msg):
        return StreamingResponse(
            generate(msg),
            media_type="text/event-stream",
        )
