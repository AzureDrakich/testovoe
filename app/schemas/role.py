from pydantic import BaseModel
from typing import List
from datetime import datetime

class PermissionBase(BaseModel):
    name: str

class PermissionCreate(PermissionBase):
    pass

class Permission(PermissionBase):
    id: int
    created_at : datetime

class RoleBase(BaseModel):
    name:str

class RoleCreate(RoleBase):
    id: int
    created_at: datetime
    permissions: List[Permission] = []