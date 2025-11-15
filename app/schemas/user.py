from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
    name:str
    surname:str
    email:str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    name:str
    surname:str
    email:str
    current_password:str
    new_password:str

class User(UserBase):
    id: int
    is_active: bool

class UserResponse(User):
    roles: List[str] = []
    permissions: List[str] = []