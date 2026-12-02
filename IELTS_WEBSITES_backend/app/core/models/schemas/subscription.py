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

from IELTS_WEBSITES_backend.app.core.models.schemas.plans import PlanWithFeatures

SubscriptionStatus = Literal["active", "cancelled", "expired", "pending", "past_due"]
ENTITLED_STATUSES = ("active", "past_due")


# Client-facing: start a purchase. The price always comes from the Plan row, never from the client.
class SubscriptionCheckoutRequest(BaseModel):
    plan_id: uuid.UUID


# Client-facing: where to send the user to pay
class SubscriptionCheckoutResponse(BaseModel):
    checkout_url: str


# Internal only: created by checkout, then activated by a verified webhook
class SubscriptionCreate(BaseModel):
    user_id: uuid.UUID
    plan_id: uuid.UUID
    status: Literal["pending", "active"] = "pending"
    starts_at: AwareDatetime
    ends_at: AwareDatetime | None = None  # None = lifetime plan

    @model_validator(mode="after")
    def check_dates(self) -> Self:
        if self.ends_at is not None and self.ends_at <= self.starts_at:
            raise ValueError("ends_at must be after starts_at")
        return self


# Internal only: applied by webhook handlers and the expiry job
class SubscriptionStatusUpdate(BaseModel):
    status: SubscriptionStatus
    ends_at: AwareDatetime | None = None
    cancelled_at: AwareDatetime | None = None


# Client-facing: cancel at the end of the paid period (default) or immediately
class SubscriptionCancelRequest(BaseModel):
    at_period_end: bool = True


class SubscriptionResponse(BaseModel):
    id: uuid.UUID
    plan_id: uuid.UUID
    status: SubscriptionStatus
    starts_at: datetime
    ends_at: datetime | None = None
    cancelled_at: datetime | None = None
    created_at: datetime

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
        # Cancelled by the user but still running until ends_at
        return self.status in ENTITLED_STATUSES and self.cancelled_at is not None


# Account page, reusing PlanWithFeatures from earlier
class SubscriptionWithPlan(SubscriptionResponse):
    plan: "PlanWithFeatures"