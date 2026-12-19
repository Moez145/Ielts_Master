import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmailVerificationConfirm(BaseModel):
    token: str = Field(min_length=20, max_length=255)


class EmailVerificationResend(BaseModel):
    email: EmailStr


class EmailVerificationMessage(BaseModel):
    message: str


class EmailVerificationTokenCreate(BaseModel):
    user_id: uuid.UUID
    token_hash: str = Field(min_length=1, max_length=255)
    expires_at: datetime


class EmailVerificationTokenInDB(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    token_hash: str
    expires_at: datetime
    used_at: datetime | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
