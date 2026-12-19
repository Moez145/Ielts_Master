import uuid
from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

WebhookProvider = Literal["stripe", "paypal", "paddle", "safepay"]


class PaymentWebhookEventBase(BaseModel):
    provider: WebhookProvider
    provider_event_id: str = Field(min_length=1, max_length=255)
    event_type: str = Field(min_length=1, max_length=100)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("provider_event_id", "event_type")
    @classmethod
    def strip_non_blank_strings(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value


# Internal only: created after webhook signature verification
class PaymentWebhookEventCreate(PaymentWebhookEventBase):
    payload: dict[str, Any]


# Admin list view: excludes raw payload
class PaymentWebhookEventAdminListItem(PaymentWebhookEventBase):
    id: uuid.UUID
    processed_at: datetime | None = None
    created_at: datetime


# Admin detail view: includes raw payload
class PaymentWebhookEventAdminDetail(PaymentWebhookEventAdminListItem):
    payload: dict[str, Any]
