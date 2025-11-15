from sqlalchemy import Table, Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.database import base

user_roles = Table(
    "user_roles",
    base.metadata,
    Column("user_id",Integer,ForeignKey("users.id"),primary_key=True),
    Column("role_id",Integer,ForeignKey("roles.id"),primary_key=True)
)

role_permissions = Table(
    "role_permissions",
    base.metadata,
    Column("role_id",Integer,ForeignKey("roles.id"),primary_key=True),
    Column("permission_id",Integer,ForeignKey("permissions.id"),primary_key=True)
)

class Role(base):
    __tablename__ = "roles"
    id = Column(Integer,primary_key=True,index=True)
    name=Column(String(50),unique=True,index=True,nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Permission(base):
    __tablename__ = "permissions"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())