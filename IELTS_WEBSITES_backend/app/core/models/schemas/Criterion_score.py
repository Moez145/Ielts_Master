import uuid

from pydantic import BaseModel, ConfigDict, Field, field_validator


class CriterionScoreBase(BaseModel):
    criterion_name: str = Field(min_length=1, max_length=100)
    band_score: float = Field(ge=0, le=9)
    explanation: str = Field(min_length=1)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("band_score")
    @classmethod
    def check_half_band(cls, v: float) -> float:
        if (v * 2) != int(v * 2):
            raise ValueError("band_score must be a multiple of 0.5")
        return v


class CriterionScoreCreate(CriterionScoreBase):
    # evaluation_id is set server-side, not accepted from the client
    pass


class CriterionScoreResponse(CriterionScoreBase):
    id: uuid.UUID
    evaluation_id: uuid.UUID