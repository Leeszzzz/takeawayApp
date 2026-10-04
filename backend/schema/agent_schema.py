from pydantic import BaseModel


class SendMessage(BaseModel):
    msg:str
    user_id:int
    chat_id:int

class UserContext(BaseModel):
    user_id: int