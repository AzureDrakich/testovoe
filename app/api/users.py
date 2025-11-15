from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserResponse, UserUpdate
from app.crud.user import update_user,get_user_roles_permissions
from app.auth.dependencies import get_current_active_user

router=APIRouter()

@router.get("/get_user",response_model=UserResponse)
def get_user(current_user=Depends(get_current_active_user),db:Session=Depends(get_db)):
    roles,permissions = get_user_roles_permissions(db,current_user.id)
    return UserResponse(
        id = current_user.id,
        name = current_user.name,
        surname = current_user.surname,
        email = current_user.email,
        is_active = current_user.is_active,
        roles = roles,
        permissions = permissions
    )

@router.put("/update_user", response_model=UserResponse)
def update_user(user_update=UserUpdate,current_user=Depends(get_current_active_user),db:Session = Depends(get_db)):
    updated_user = update_user(db,current_user.id,user_update)
    if not user_update:
        raise HTTPException(status_code=404)
    roles,permissions = get_user_roles_permissions(db,current_user.id)
    return UserResponse(
        id= current_user.id,
        name = current_user.name,
        surname = current_user.surname,
        email = current_user.email,
        is_active = current_user.is_active,
        roles=roles,
        permissions=permissions
    )