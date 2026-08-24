import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api.user import router as user_router
from api.merchant import router as merchant_router
from api.dish import router as dish_router
from api.classification import router as classification_router
from api.order import router as order_router
from api.agent import router as agent_router
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/images", StaticFiles(directory="static/images"))

app.include_router(user_router)
app.include_router(merchant_router)
app.include_router(dish_router)
app.include_router(classification_router)
app.include_router(order_router)
app.include_router(agent_router)
@app.get("/")
def read_root():
    return {"version": "1.0"}

if __name__ == '__main__':
    print("\nServer: http://127.0.0.1:8000\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
