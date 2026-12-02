import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EvaluationModelBase(BaseModel):
    model_name: str = Field(min_length=1, max_length=255)
    provider: str = Field(min_length=1, max_length=100)
    model_version: str | None = Field(default=None, max_length=100)
    evaluation_type: str = Field(min_length=1, max_length=50)

    model_config = ConfigDict(from_attributes=True)


class EvaluationModelCreate(EvaluationModelBase):
    is_active: bool = True


class EvaluationModelUpdate(BaseModel):
    model_name: str | None = Field(default=None, min_length=1, max_length=255)
    provider: str | None = Field(default=None, min_length=1, max_length=100)
    model_version: str | None = Field(default=None, max_length=100)
    evaluation_type: str | None = Field(default=None, min_length=1, max_length=50)
    is_active: bool | None = None


class EvaluationModelResponse(EvaluationModelBase):
    id: uuid.UUID
    is_active: bool
    created_at: datetime