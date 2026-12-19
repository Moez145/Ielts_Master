import uuid
from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

from app.core.models.schemas.plan_features import PlanFeatureResponse

BillingInterval = Literal["monthly", "quarterly", "yearly", "lifetime"]


class PlanBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    billing_interval: BillingInterval

    model_config = ConfigDict(from_attributes=True)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Plan name cannot be blank")

        return value

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str) -> str:
        value = value.strip().upper()

        if len(value) != 3 or not value.isalpha():
            raise ValueError("currency must be a 3-letter ISO 4217 code")

        return value


# Admin only
class PlanCreate(PlanBase):
    is_active: bool = True


# Admin only
class PlanUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    is_active: bool | None = None

    @field_validator("name")
    @classmethod
    def validate_name(cls, value: str | None) -> str | None:
        if value is None:
            return None

        value = value.strip()

        if not value:
            raise ValueError("Plan name cannot be blank")

        return value


# Public pricing page
class PlanResponse(PlanBase):
    id: uuid.UUID
    is_active: bool
    created_at: datetime


# Pricing page with features
class PlanWithFeatures(PlanResponse):
    features: list[PlanFeatureResponse] = Field(default_factory=list)
