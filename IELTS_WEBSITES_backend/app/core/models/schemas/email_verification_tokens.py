import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Client-facing: confirm an email with the raw token from the link
class EmailVerificationConfirm(BaseModel):
    token: str = Field(min_length=20, max_length=255)


# Client-facing: ask for a new verification email
class EmailVerificationResend(BaseModel):
    email: EmailStr


# Client-facing: generic result for confirm/resend
class EmailVerificationMessage(BaseModel):
    message: str


# Internal only: used by your service layer, never returned from a route
class EmailVerificationTokenCreate(BaseModel):
    user_id: uuid.UUID
    token_hash: str = Field(min_length=1, max_length=255)
    expires_at: datetime


class EmailVerificationTokenInDB(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    token_hash: str
    expires_at: datetime
    used_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)