from fastapi.responses import StreamingResponse
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from langchain.tools import tool ,ToolRuntime
from pydantic import BaseModel

from core.db import get_db
from service.dish_service import DishService
from service.order_service import OrderService

dish_service = DishService()
order_service = OrderService()


class UserContext(BaseModel):
    user_id: int


@tool
def query_dish():
    """查询所有菜品"""
    db = next(get_db())
    try:
        dishes = dish_service.get_dish_all(db)
        return list(dish.to_dict() for dish in dishes)
    finally:
        db.close()


@tool
def query_order_by_user_id(runtime:ToolRuntime[UserContext]):
    """根据userId查询订单"""
    db = next(get_db())
    user_id = runtime.context.user_id
    try:
        orders = order_service.get_orders_user_id(user_id, db)
        return list(order.to_dict() for order in orders)
    finally:
        db.close()

@tool
def query_items_by_order_id(order_id,runtime:ToolRuntime[UserContext]):
    """
    根据order_id查询订单物品
    Args:
        order_id:所要查订单id
    """
    db = next(get_db())
    user_id = runtime.context.user_id
    order_ids_tuple = order_service.get_order_ids_by_user_id(user_id, db)
    order_ids_real = list(order_id_tuple[0] for order_id_tuple in order_ids_tuple)
    if order_id not in order_ids_real:
        return "不可查询ta人订单"
    elif order_id in order_ids_real:
        items = order_service.get_items_by_order_id(order_id, db)
        return list(item.to_dict() for item in items)
    else:
        return "未知错误"

llm = init_chat_model("deepseek:deepseek-v4-flash")
agent = create_agent(
    model=llm,
    tools=[query_dish, query_order_by_user_id,query_items_by_order_id],
    system_prompt="你是一个乐于助人的助手，擅长使用工具解决问题，一般使用中文对话"
)


async def generate(msg, user_id):
    async for mode, data in agent.astream(
            {"messages": [HumanMessage(content=msg)]},
            stream_mode=["messages", "updates"],
            context=UserContext(user_id=user_id)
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

    def send_message(self, msg, user_id):
        return StreamingResponse(
            generate(msg, user_id),
            media_type="text/event-stream",
        )
