from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.schemas.user import (UserResponse, UserRegister)
from app.schemas.token import Token
from app.core.database import get_db
from app.services.auth import register_user, authenticate_user
from app.core.security import create_access_token


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)



# USER REGISTRATION
@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):
    user = register_user(user_data=user_data, db=db)
    return user



# USER LOGIN
@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    user = authenticate_user(email=form_data.username, password=form_data.password, db=db)

    access_token = create_access_token(data={"sub": str(user.id)})

    return Token(
        access_token=access_token,
        token_type="bearer"
    )
