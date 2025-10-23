from pydantic import BaseModel, EmailStr, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: int


class LoginRequest(BaseModel):
    username: EmailStr = Field(alias="username")
    password: str

    class Config:
        populate_by_name = True
