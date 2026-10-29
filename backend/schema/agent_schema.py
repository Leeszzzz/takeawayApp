from pydantic import BaseModel


class SendMessage(BaseModel):
    msg:str
    chat_id:int

class UserContext(BaseModel):
    user_id: int