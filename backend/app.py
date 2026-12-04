import aiosqlite
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_deepseek import ChatDeepSeek
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

from api.user import router as user_router
from api.merchant import router as merchant_router
from api.dish import router as dish_router
from api.classification import router as classification_router
from api.order import router as order_router
from api.agent import router as agent_router
from api.chat import router as chat_router
from api.auth import router as auth_router
from agent.tools import *

@asynccontextmanager
async def lifespan(app:FastAPI):
    llm = init_chat_model("deepseek:deepseek-v4-flash")
    # llm = ChatDeepSeek(
    #     base_url="http://localhost:6657/v1",
    #     api_key="your_api_key",
    #     model="model_name"
    # )
    conn = await aiosqlite.connect("chat.db")
    checkpointer = AsyncSqliteSaver(conn)
    agent = create_agent(
        model=llm,
        tools=[query_dish, query_order_by_user_id, query_items_by_order_id],
        system_prompt="你是外卖的个人助手，擅长使用工具解决问题，一般使用中文对话",
        checkpointer=checkpointer
    )

    app.state.llm = llm
    app.state.agent = agent
    app.state.checkpointer = checkpointer
    app.state.chat_conn = conn

    yield
app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/images", StaticFiles(directory="static/images"))

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(merchant_router)
app.include_router(dish_router)
app.include_router(classification_router)
app.include_router(order_router)
app.include_router(agent_router)
app.include_router(chat_router)
@app.get("/")
def read_root():
    return {"version": "1.0"}

if __name__ == '__main__':
    print("\nServer: http://127.0.0.1:8000\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
