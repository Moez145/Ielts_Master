import uuid
from datetime import datetime
from typing import Any

from pydantic import AliasChoices, BaseModel, ConfigDict, Field

from IELTS_WEBSITES_backend.app.core.models.schemas.question_media_Assets import QuestionMediaAssetDetail
from IELTS_WEBSITES_backend.app.core.models.schemas.question_options import QuestionOptionPublic


class QuestionBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    content: str = Field(min_length=1)
    display_order: int = Field(ge=0)

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


# Admin only: group_id comes from the URL, version starts at 1
class QuestionCreate(QuestionBase):
    is_active: bool = True
    # DB column is "metadata", the ORM attribute is "extra_metadata"
    extra_metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices("extra_metadata", "metadata"),
        serialization_alias="metadata",
    )


# Admin only: group_id is immutable
class QuestionUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=255)
    content: str | None = Field(default=None, min_length=1)
    display_order: int | None = Field(default=None, ge=0)
    is_active: bool | None = None
    extra_metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices("extra_metadata", "metadata"),
    )

    model_config = ConfigDict(populate_by_name=True)


# Admin view: everything, still no answer key
class QuestionAdminResponse(QuestionBase):
    id: uuid.UUID
    group_id: uuid.UUID
    is_active: bool
    version: int = Field(ge=1)
    extra_metadata: dict[str, Any] | None = Field(
        default=None,
        validation_alias=AliasChoices("extra_metadata", "metadata"),
        serialization_alias="metadata",
    )
    created_at: datetime
    updated_at: datetime


# Learner-facing: no metadata, version or timestamps
class QuestionPublic(BaseModel):
    id: uuid.UUID
    group_id: uuid.UUID
    title: str
    content: str
    display_order: int
    options: list["QuestionOptionPublic"] = []
    media: list["QuestionMediaAssetDetail"] = []

    model_config = ConfigDict(from_attributes=True)
