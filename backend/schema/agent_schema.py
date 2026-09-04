from pydantic import BaseModel


class SendMessage(BaseModel):
    msg:str
    user_id:int