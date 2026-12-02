import re
import unicodedata
import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()
    return value


class TagBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=1000)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        v = " ".join(v.split())
        if not slugify(v):
            raise ValueError("name must contain letters or digits")
        return v


# Admin only: slug is generated from name unless given
class TagCreate(TagBase):
    slug: str | None = Field(default=None, max_length=120)

    @field_validator("slug")
    @classmethod
    def check_slug(cls, v: str | None) -> str | None:
        if v is not None and not SLUG_PATTERN.match(v):
            raise ValueError("slug must be lowercase letters, digits and hyphens")
        return v


# Admin only: slug is immutable, so links and filters keep working
class TagUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=1000)

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str | None) -> str | None:
        return " ".join(v.split()) if v is not None else v


# Learner-facing: no description or timestamps, for nesting inside questions
class TagPublic(BaseModel):
    id: uuid.UUID
    name: str
    slug: str

    model_config = ConfigDict(from_attributes=True)


class TagResponse(TagBase):
    id: uuid.UUID
    slug: str
    created_at: datetime


# Admin list with usage counts
class TagWithCount(TagResponse):
    question_count: int = Field(ge=0)