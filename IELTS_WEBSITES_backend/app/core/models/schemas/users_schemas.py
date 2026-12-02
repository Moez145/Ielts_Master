from pydantic import BaseModel, EmailStr, ConfigDict, Field
from datetime import datetime
from uuid import UUID


# 1. Schema for User Registration
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# 2. Schema for User Update
class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=100)
    email: EmailStr | None = None


# 3. Schema for User Password Update
class UserPasswordUpdate(BaseModel):
    new_password: str = Field(min_length=8, max_length=128)


# 4. Schema for User Response
class UserResponse(BaseModel):
    id: UUID
    username: str
    email: EmailStr
    is_active: bool
    is_verified: bool
    is_superuser: bool
    last_login_at: datetime | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# 5. Schema for User Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str