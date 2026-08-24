from pydantic import BaseModel


class SendMessage(BaseModel):
    msg:str