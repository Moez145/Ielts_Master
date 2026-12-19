import uuid
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class CriterionScoreBase(BaseModel):
    criterion_name: str = Field(min_length=1, max_length=100)
    band_score: float = Field(ge=0, le=9)
    explanation: str = Field(min_length=1)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("criterion_name", "explanation")
    @classmethod
    def strip_non_blank(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("Field cannot be blank or whitespace only")
        return cleaned

    @field_validator("band_score")
    @classmethod
    def check_half_band(cls, v: float) -> float:
        scaled = Decimal(str(v)) * Decimal("2")
        if scaled != scaled.to_integral_value():
            raise ValueError("band_score must be a multiple of 0.5")
        return v


class CriterionScoreCreate(CriterionScoreBase):
    # evaluation_id is set server-side, not accepted from the client
    pass


class CriterionScoreUpdate(BaseModel):
    band_score: float | None = Field(default=None, ge=0, le=9)
    explanation: str | None = Field(default=None, min_length=1)

    @field_validator("explanation")
    @classmethod
    def strip_optional_explanation(cls, v: str | None) -> str | None:
        if v is None:
            return None
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("explanation cannot be blank or whitespace only")
        return cleaned

    @field_validator("band_score")
    @classmethod
    def check_optional_half_band(cls, v: float | None) -> float | None:
        if v is None:
            return None
        scaled = Decimal(str(v)) * Decimal("2")
        if scaled != scaled.to_integral_value():
            raise ValueError("band_score must be a multiple of 0.5")
        return v


class CriterionScoreResponse(CriterionScoreBase):
    id: uuid.UUID
    evaluation_id: uuid.UUID