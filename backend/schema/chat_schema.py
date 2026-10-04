from pydantic import BaseModel


class CreateChat(BaseModel):
    user_id: int
    name: str