import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

OAuthProvider = Literal["google", "apple", "facebook", "github"]


class OAuthAccountBase(BaseModel):
    provider: OAuthProvider
    provider_user_id: str = Field(min_length=1, max_length=255)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("provider_user_id")
    @classmethod
    def strip_provider_user_id(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("provider_user_id cannot be blank")

        return value


# Internal only: created after OAuth token verification
class OAuthAccountCreate(OAuthAccountBase):
    user_id: uuid.UUID


# Client-facing response
class OAuthAccountResponse(BaseModel):
    id: uuid.UUID
    provider: OAuthProvider
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
