import uuid
from datetime import datetime
from typing import Self

from pydantic import BaseModel, ConfigDict, Field, field_validator,model_validator
from app.core.models.schemas.passage_media_assets import PassageMediaAssetDetail


class PassageBase(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    content: str = Field(min_length=1, max_length=50000)
    passage_type: str = Field(min_length=1, max_length=50)
    display_order: int = Field(default=0, ge=0)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("content", "passage_type")
    @classmethod
    def strip_required_strings(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Field cannot be blank or whitespace only")
        return value

    @field_validator("title")
    @classmethod
    def strip_title(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = value.strip()
        if not value:
            raise ValueError("Title cannot be blank")
        return value


class PassageCreate(PassageBase):
    pass


class PassageUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    content: str | None = Field(default=None, min_length=1, max_length=50000)
    passage_type: str | None = Field(default=None, min_length=1, max_length=50)
    display_order: int | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_update_fields(self) -> Self:
        for field in ("content", "passage_type", "title"):
            value = getattr(self, field)

            if value is None:
                if (
                    field in ("content", "passage_type")
                    and field in self.model_fields_set
                ):
                    raise ValueError(f"{field} cannot be null")
                continue

            if not value.strip():
                raise ValueError(f"{field} cannot be blank")

        return self


class PassageResponse(PassageBase):
    id: uuid.UUID
    section_id: uuid.UUID
    word_count: int = Field(ge=0)
    created_at: datetime
    updated_at: datetime


class PassageWithMedia(PassageResponse):
    media: list[PassageMediaAssetDetail] = Field(default_factory=list)
