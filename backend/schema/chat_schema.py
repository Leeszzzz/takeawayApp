from pydantic import BaseModel


class CreateChat(BaseModel):
    user_id: int
    name: str

class UpdateChat(BaseModel):
    chat_id: int
    name: str

class GenerateAndUpdateChatName(BaseModel):
    chat_id: int