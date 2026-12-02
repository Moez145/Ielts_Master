import re
import uuid

from pydantic import BaseModel, ConfigDict, Field, field_validator

FEATURE_KEY_PATTERN = re.compile(r"^[a-z][a-z0-9_]*$")


class PlanFeatureBase(BaseModel):
    feature_key: str = Field(min_length=1, max_length=100)
    feature_name: str = Field(min_length=1, max_length=255)
    feature_limit: int | None = Field(default=None, ge=0)
    is_enabled: bool = True

    model_config = ConfigDict(from_attributes=True)

    @field_validator("feature_key")
    @classmethod
    def check_feature_key(cls, v: str) -> str:
        if not FEATURE_KEY_PATTERN.match(v):
            raise ValueError("feature_key must be snake_case, e.g. 'writing_evaluations'")
        return v


# Admin only: plan_id comes from the URL
class PlanFeatureCreate(PlanFeatureBase):
    pass


# Admin only. feature_key is immutable because code checks it
class PlanFeatureUpdate(BaseModel):
    feature_name: str | None = Field(default=None, min_length=1, max_length=255)
    feature_limit: int | None = Field(default=None, ge=0)
    is_enabled: bool | None = None


class PlanFeatureResponse(PlanFeatureBase):
    id: uuid.UUID
    plan_id: uuid.UUID