from pydantic import BaseModel, EmailStr
from typing import Optional

class LoginRequest(BaseModel):
    email:EmailStr
    password:str

class UserUpdate(BaseModel):
    name: str  = None
    surname: str = None
    email: str = None
    current_password: str = None
    new_password: str = None
class RegisterRequest(BaseModel):
    name: str
    surname:str
    email:EmailStr
    password:str
    confirm_password:str

class Token(BaseModel):
    access_token:str
    token_type:str
    msg:str


class TokenData(BaseModel):
    id: Optional[int] = None
    email: Optional[str] = None