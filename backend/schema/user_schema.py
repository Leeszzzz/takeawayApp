from pydantic import BaseModel, Field


class RegisterIn(BaseModel):
    phone: str = Field(pattern=r"^1[3-9]\d{9}$")
    password: str = Field(min_length=8, max_length=16)
    name: str = Field(default="用户", max_length=20)
    address: str | None = Field(default=None, max_length=50)


class LoginIn(BaseModel):
    phone: str
    password: str


class UserOut(BaseModel):
    id: int
    code: str
    name: str
    phone: str | None
    address: str | None
    avatar: str | None
    model_config = {"from_attributes": True}


class LoginOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut

class UserInfo(BaseModel):
    name: str
    address: str | None
    phone: str | None