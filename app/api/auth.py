from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from datetime import timedelta
from app.database import get_db
from app.schemas.auth import LoginRequest, RegisterRequest, Token
from app.schemas.user import UserResponse, UserBase
from app.crud.user import create_user, authenticate_user, delete_user, update_user#get_user_roles_permissions
from app.auth.jwt import create_token
from app.models.user import User
from app.auth.dependencies import get_current_active_user
from app.crud.user import get_user_by_id
from app.schemas.auth import UserUpdate
from app.config import settings

router = APIRouter()
security = HTTPBearer()

@router.post("/register",response_model=UserResponse)
def register(data:RegisterRequest,db:Session=Depends(get_db)):
    if data.password != data.confirm_password:
        raise HTTPException(status_code=400)
    user = create_user(db,data)
    #roles,permissions = get_user_roles_permissions(db,user.id)
    return UserResponse(
        id=user.id,
        name = user.name,
        surname = user.surname,
        email = user.email,
        is_active= user.is_active,
        #roles=roles,
        #permissions=permissions
    )

@router.post("/login",response_model=Token)
def login(data:LoginRequest,db:Session=Depends(get_db)):
    user = authenticate_user(db,data.email,data.password)
    if not user:
        raise HTTPException(status_code=401)
    access_token_expires = timedelta(minutes=settings.token_expire_minutes)
    access_token = create_token(
        data={"id":user.id,"email":user.email},
        expires_data=access_token_expires
    )
    return Token(
        access_token = access_token,
        token_type = "bearer",
        msg = f"Succefully logged in as {user.name}"
    )

@router.post("/update",response_model=UserResponse)
def update(
        user_update:UserUpdate,
        current_user: User = Depends(get_current_active_user),
        db: Session = Depends(get_db)
):
    result = update_user(db,current_user.id, user_update,user_update.current_password)
    if not result:
        raise HTTPException(
            status_code=404
        )
    response = UserResponse(
        name = result.name,
        surname=result.surname,
        email=result.email,
        password= result.password
    )
    return response

@router.post("/logout")
def logout(id,db:Session=Depends(get_db)):
    delete_user(db,id)

@router.put("/users/self", response_model=UserResponse)
def get_self_user(current_user:User = Depends(get_current_active_user),db:Session=Depends(get_db)):
    response = UserResponse(
        name = current_user.name,
        surname = current_user.surname,
        email = current_user.email
    )
    return response

