import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Client-facing: request a reset link
class PasswordResetRequest(BaseModel):
    email: EmailStr


# Client-facing: set a new password using the raw token from the email link
class PasswordResetConfirm(BaseModel):
    token: str = Field(min_length=20, max_length=255)
    new_password: str = Field(min_length=8, max_length=128)


# Client-facing: generic result for both endpoints
class PasswordResetMessage(BaseModel):
    message: str


# Internal only: used by the service layer
class PasswordResetTokenCreate(BaseModel):
    user_id: uuid.UUID
    token_hash: str = Field(min_length=1, max_length=255)
    expires_at: datetime


class PasswordResetTokenInDB(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    token_hash: str
    expires_at: datetime
    used_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)