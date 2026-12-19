import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Client-facing: exchange a refresh token for a new access token.
# Skip this if you read the token from an httpOnly cookie.
class TokenRefreshRequest(BaseModel):
    refresh_token: str = Field(min_length=20, max_length=512)


# Client-facing: returned by login and refresh. The refresh token is rotated on each use.
class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int  # access token lifetime in seconds


# Internal only: used by the auth service
class RefreshTokenCreate(BaseModel):
    user_id: uuid.UUID
    token_hash: str = Field(min_length=1, max_length=255)
    expires_at: datetime


class RefreshTokenInDB(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    token_hash: str
    expires_at: datetime
    revoked_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Client-facing: "where am I signed in" list. No hash, and the raw token is not recoverable.
class SessionResponse(BaseModel):
    id: uuid.UUID
    created_at: datetime
    expires_at: datetime

    model_config = ConfigDict(from_attributes=True)
