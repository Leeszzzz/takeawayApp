from fastapi.responses import StreamingResponse
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool


@tool
def query_dish():
    """查询各种菜品"""
    return "长沙臭豆腐"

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
                chunk,meta = data
                if chunk.content:
                    yield f"event:content\ndata:{chunk.content}\n\n"
                reasoning_content = chunk.additional_kwargs.get("reasoning_content","")
                if reasoning_content:
                    yield f"event:reasoning_content\ndata:{reasoning_content}\n\n"
            case "updates":
                for key,value in data.items():
                    for message in value["messages"]:
                        if hasattr(message,"tool_calls") and message.tool_calls:
                            yield f"event:tool_calls\ndata:{message.tool_calls[0]["name"]}\n\n"
                        if message.type == "tool":
                            yield f"event:tool_return\ndata:{message.content}\n\n"

class AgentService:

    def send_message(self, msg):
        return StreamingResponse(
            generate(msg),
            media_type="text/event-stream",
        )
