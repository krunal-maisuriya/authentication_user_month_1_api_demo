import jwt

from fastapi import HTTPException, status
from datetime import datetime, timezone, timedelta
from pwdlib import PasswordHash

from app.core.config import settings


# Password hashing
password_hash = PasswordHash.recommended()

# Hash password
def hash_password(password: str) -> str:
    return password_hash.hash(password)

# Password Verify
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)



# Generate JWT Access token
def create_access_token(data: dict) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    token = jwt.encode(
        to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM
    )
    return token



# Decode Access token
def decode_access_token(token: str):
    try:
        payload = jwt.decode(
            token, 
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        
        return payload

    except jwt.InvalidTokenError:
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Token invalid")
