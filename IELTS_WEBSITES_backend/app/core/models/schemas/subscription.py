import uuid
from datetime import datetime, timezone
from typing import Literal, Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    computed_field,
    model_validator,
)

from app.core.models.schemas.plans import PlanWithFeatures


SubscriptionStatus = Literal[
    "active",
    "cancelled",
    "expired",
    "pending",
    "past_due",
]

ENTITLED_STATUSES = ("active", "past_due")


# Client-facing: start a purchase
class SubscriptionCheckoutRequest(BaseModel):
    plan_id: uuid.UUID


# Client-facing: payment provider checkout URL
class SubscriptionCheckoutResponse(BaseModel):
    checkout_url: str


# Internal only: created by checkout
class SubscriptionCreate(BaseModel):
    user_id: uuid.UUID
    plan_id: uuid.UUID
    status: Literal["pending", "active"] = "pending"
    starts_at: AwareDatetime
    ends_at: AwareDatetime | None = None

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.ends_at is not None and self.ends_at <= self.starts_at:
            raise ValueError("ends_at must be after starts_at")

        return self


# Internal only: webhook and expiry-job updates
class SubscriptionStatusUpdate(BaseModel):
    status: SubscriptionStatus
    ends_at: AwareDatetime | None = None
    cancelled_at: AwareDatetime | None = None

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.ends_at is not None and self.ends_at <= datetime.now(timezone.utc):
            if self.status in ("active", "past_due"):
                raise ValueError(
                    "An entitled subscription cannot have an expired end date"
                )

        if self.status == "cancelled" and self.cancelled_at is None:
            raise ValueError(
                "cancelled_at is required when status is cancelled"
            )

        return self


# Client-facing: cancellation request
class SubscriptionCancelRequest(BaseModel):
    at_period_end: bool = True


# Standard subscription response
class SubscriptionResponse(BaseModel):
    id: uuid.UUID
    plan_id: uuid.UUID
    status: SubscriptionStatus
    starts_at: AwareDatetime
    ends_at: AwareDatetime | None = None
    cancelled_at: AwareDatetime | None = None
    created_at: AwareDatetime

    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def is_entitled(self) -> bool:
        now = datetime.now(timezone.utc)

        return (
            self.status in ENTITLED_STATUSES
            and self.starts_at <= now
            and (self.ends_at is None or self.ends_at > now)
        )

    @computed_field
    @property
    def cancel_scheduled(self) -> bool:
        return (
            self.status in ENTITLED_STATUSES
            and self.cancelled_at is not None
            and self.ends_at is not None
            and self.ends_at > datetime.now(timezone.utc)
        )


# Account page: subscription with plan details
class SubscriptionWithPlan(SubscriptionResponse):
    plan: PlanWithFeatures
