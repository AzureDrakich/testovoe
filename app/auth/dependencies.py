from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database import get_db
from app.auth.jwt import verify_token
from app.models.user import User
from jose import JWTError, jwt
from app.config import settings
from app.crud.user import get_user_by_id, get_user_by_email #get_user_roles_permissions

security = HTTPBearer()
def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security),
        db:Session = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED
    )
    try:
        payload = jwt.decode(
            credentials.credentials,
            settings.key,
            algorithms=[settings.alg]
        )
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(User).filter(User.id == user_id).first()
    if user is None or not user.is_active:
        raise credentials_exception
    return user

def get_current_active_user(current_user: User = Depends(get_current_user)):
    if not current_user:
        return HTTPException(status_code=400)
    return current_user

#def role_required(required_roles):
#    def role_check(current_user=Depends(get_current_active_user),db:Session=Depends(get_db)):
#        user_roles, _ = get_user_roles_permissions(db,current_user.id)
#        if not any(role in user_roles for role in required_roles):
#            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
#        return current_user
#    return role_check

#def permission_required(requeired_permissions):
#    def permission_check(current_user = Depends(get_current_active_user),db:Session=Depends(get_db)):
#        _, user_permissions = get_user_roles_permissions(db,current_user.id)
#        if not any(permission in user_permissions for permission in required_permissions):
#            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
#        return current_user
#    return permission_check

