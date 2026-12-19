import uuid
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


class EvaluationModelBase(BaseModel):
    model_name: str = Field(min_length=1, max_length=255)
    provider: str = Field(min_length=1, max_length=100)
    model_version: str | None = Field(default=None, max_length=100)
    evaluation_type: str = Field(min_length=1, max_length=50)

    model_config = ConfigDict(from_attributes=True)

    @field_validator(
        "model_name",
        "provider",
        "evaluation_type",
    )
    @classmethod
    def strip_required_strings(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value

    @field_validator("model_version")
    @classmethod
    def strip_model_version(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        return value or None


class EvaluationModelCreate(EvaluationModelBase):
    is_active: bool = True


class EvaluationModelUpdate(BaseModel):
    model_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=255,
    )
    provider: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )
    model_version: str | None = Field(
        default=None,
        max_length=100,
    )
    evaluation_type: str | None = Field(
        default=None,
        min_length=1,
        max_length=50,
    )
    is_active: bool | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator(
        "model_name",
        "provider",
        "evaluation_type",
    )
    @classmethod
    def strip_optional_strings(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value

    @field_validator("model_version")
    @classmethod
    def strip_optional_version(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        return value or None


class EvaluationModelResponse(EvaluationModelBase):
    id: uuid.UUID
    is_active: bool
    created_at: datetime
