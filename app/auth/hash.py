from passlib.context import CryptContext
from app.config import settings

password_context = CryptContext(schemes=["bcrypt"])

def verify_password(plain_password, hashed_password):
    return password_context.verify(plain_password,hashed_password)

def get_password_hash(password):
    return password_context.hash(password)