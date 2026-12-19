import uuid
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


class PasswordResetRequest(BaseModel):
    email: EmailStr


class PasswordResetConfirm(BaseModel):
    token: str = Field(min_length=20, max_length=255)
    new_password: str = Field(min_length=8, max_length=128)

    @field_validator("new_password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Password cannot be blank or whitespace only")
        return value


class PasswordResetMessage(BaseModel):
    message: str


class PasswordResetTokenCreate(BaseModel):
    user_id: uuid.UUID
    token_hash: str = Field(min_length=1, max_length=255)
    expires_at: datetime

    @field_validator("token_hash")
    @classmethod
    def validate_token_hash(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Token hash cannot be blank")
        return value


class PasswordResetTokenInDB(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    token_hash: str
    expires_at: datetime
    used_at: datetime | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
