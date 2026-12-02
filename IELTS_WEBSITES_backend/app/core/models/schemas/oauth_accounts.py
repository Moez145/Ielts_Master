import uuid
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

OAuthProvider = Literal["google", "apple", "facebook", "github"]


class OAuthAccountBase(BaseModel):
    provider: OAuthProvider
    provider_user_id: str = Field(min_length=1, max_length=255)

    model_config = ConfigDict(from_attributes=True)


# Internal only: created by the OAuth callback after the provider's token is verified
class OAuthAccountCreate(OAuthAccountBase):
    user_id: uuid.UUID


# Client-facing: provider_user_id is not needed to show "Google connected"
class OAuthAccountResponse(BaseModel):
    id: uuid.UUID
    provider: OAuthProvider
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)