import re
import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

ROLE_NAME_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")


class RoleBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("name")
    @classmethod
    def check_name(cls, v: str) -> str:
        v = v.strip().lower()
        if not ROLE_NAME_PATTERN.match(v):
            raise ValueError("name must be snake_case, e.g. 'content_editor'")
        return v


# Admin only
class RoleCreate(RoleBase):
    pass


# Admin only: name is immutable because code and tokens refer to it
class RoleUpdate(BaseModel):
    description: str | None = None


class RoleResponse(RoleBase):
    id: uuid.UUID
    created_at: datetime


# Lightweight form for nesting inside a user response
class RoleSummary(BaseModel):
    id: uuid.UUID
    name: str

    model_config = ConfigDict(from_attributes=True)
