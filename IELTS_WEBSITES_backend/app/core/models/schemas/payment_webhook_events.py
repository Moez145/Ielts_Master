import uuid
from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

# Adjust to the providers you actually support
WebhookProvider = Literal["stripe", "paypal", "paddle", "safepay"]


class PaymentWebhookEventBase(BaseModel):
    provider: WebhookProvider
    provider_event_id: str = Field(min_length=1, max_length=255)
    event_type: str = Field(min_length=1, max_length=100)

    model_config = ConfigDict(from_attributes=True)


# Internal only: built by the webhook endpoint after the signature is verified
class PaymentWebhookEventCreate(PaymentWebhookEventBase):
    payload: dict[str, Any]


# Admin list view: no payload, so listing stays small and PII stays out
class PaymentWebhookEventAdminListItem(PaymentWebhookEventBase):
    id: uuid.UUID
    processed_at: datetime | None = None
    created_at: datetime


# Admin detail view: includes the raw payload for debugging
class PaymentWebhookEventAdminDetail(PaymentWebhookEventAdminListItem):
    payload: dict[str, Any]