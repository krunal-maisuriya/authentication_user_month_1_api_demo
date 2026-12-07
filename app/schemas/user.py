from pydantic import BaseModel, Field, EmailStr, ConfigDict


# Create User Register Request
class UserRegister(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=7, max_length=256)


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=7, max_length=256)


class UserUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool

    model_config = ConfigDict(from_attributes=True)