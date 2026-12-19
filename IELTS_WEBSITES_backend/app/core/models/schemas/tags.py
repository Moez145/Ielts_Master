import re
import unicodedata
import uuid
from typing import Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode()
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()
    return value


def validate_name(value: str) -> str:
    value = " ".join(value.split())

    if not value or not slugify(value):
        raise ValueError("name must contain letters or digits")

    return value


class TagBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=1000)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        return validate_name(v)

    @field_validator("description")
    @classmethod
    def clean_description(cls, v: str | None) -> str | None:
        if v is None:
            return None

        v = v.strip()
        return v or None


# Admin only
class TagCreate(TagBase):
    slug: str | None = Field(default=None, max_length=120)

    @field_validator("slug")
    @classmethod
    def check_slug(cls, v: str | None) -> str | None:
        if v is not None:
            v = v.strip()

            if not SLUG_PATTERN.fullmatch(v):
                raise ValueError(
                    "slug must contain lowercase letters, digits "
                    "and single hyphens between words"
                )

        return v

    @model_validator(mode="after")
    def generate_slug(self) -> Self:
        if self.slug is None:
            self.slug = slugify(self.name)

        if not self.slug:
            raise ValueError("Could not generate a valid slug from name")

        return self


# Admin only: slug is immutable
class TagUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=1000)

    @field_validator("name")
    @classmethod
    def clean_name(cls, v: str | None) -> str | None:
        return validate_name(v) if v is not None else None

    @field_validator("description")
    @classmethod
    def clean_description(cls, v: str | None) -> str | None:
        if v is None:
            return None

        v = v.strip()
        return v or None

    @model_validator(mode="after")
    def validate_update(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")

        return self


# Learner-facing
class TagPublic(BaseModel):
    id: uuid.UUID
    name: str
    slug: str

    model_config = ConfigDict(from_attributes=True)


# Standard response
class TagResponse(TagBase):
    id: uuid.UUID
    slug: str
    created_at: AwareDatetime


# Admin list with usage counts
class TagWithCount(TagResponse):
    question_count: int = Field(ge=0)
