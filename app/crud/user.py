from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models.user import User
from app.models.role import Role
from app.schemas.user import UserCreate, UserUpdate
from app.auth.hash import get_password_hash, verify_password

def get_user_by_email(db:Session, email):
    return db.query(User).filter(User.email == email).first()

def get_user_by_id(db:Session, id):
    return db.query(User).filter(User.id == id).first()


def create_user(db:Session, user: UserCreate):
    db_user = get_user_by_email(db,email=user.email)
    if db_user:
        raise Exception("User Already exists")
    hashed_password = get_password_hash(user.password)
    db_user = User(
        name = user.name,
        surname = user.surname,
        email = user.email,
        password_hash = hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db:Session, email, password):
    user = get_user_by_email(db,email)
    if not user:
        return False
    if not verify_password(password, user.password_hash):
        return False
    if not user.is_active:
        return False
    return user

def update_user(db:Session, id, user_update:UserUpdate):
    db_user = get_user_by_id(db,id)
    if not db_user:
        return None
    update_data = user_update.dict()
    if "new_password" in update_data:
        raise Exception
    if not verify_password(update_data["current_password"], db_user.password_hash):
        raise Exception
    db_user.password_hash = get_password_hash(update_data["new_password"])
    del update_data["new_password"]
    del update_data["current_password"]
    for field, value in update_data.items():
        if value is not None:
            setattr(db_user,field,value)
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db:Session,id):
    db_user = get_user_by_id(db,id)
    if not db_user:
        return None
    db_user.is_active = False
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_roles_permissions(db:Session,id):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        return [],[]
    roles=[]
    permissions=[]
    for role in user.roles:
        roles.append(role.name)
        for permission in role.permissions:
            permissions.append(permission.name)
    return roles,permissions

