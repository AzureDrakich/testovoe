from datetime import datetime, timedelta
from app.config import settings
from jose import JWTError, jwt
from app.schemas.auth import TokenData

def create_token(data:dict, expires_data: timedelta=None):
    to_encode = data.copy()
    if expires_data:
        expire = datetime.utcnow() + expires_data
    else:
        expire = datetime.utcnow() + expires_data(minutes=settings.token_expire_minutes)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.key, algorithm=settings.alg)
    return encoded_jwt

def verify_token(token):
    try:
        payload = jwt.decode(token,settings.key, algorithms=[settings.alg])
        id: int = payload.get("id")
        email: str = payload.get("email")
        if id is None or email is None:
            raise JWTError("Invalid token")
        return TokenData(id=id,email=email)
    except JWTError:
        raise JWTError("Invalid credentials")