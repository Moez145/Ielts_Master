import uuid
from datetime import datetime
from decimal import Decimal
from typing import Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

PaymentStatus = Literal[
    "pending",
    "successful",
    "failed",
    "refunded",
    "cancelled",
]


class PaymentBase(BaseModel):
    amount: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2,
    )
    currency: str = Field(min_length=3, max_length=3)

    model_config = ConfigDict(from_attributes=True)

    @field_validator("currency")
    @classmethod
    def normalize_currency(cls, value: str) -> str:
        value = value.strip().upper()

        if len(value) != 3 or not value.isalpha():
            raise ValueError("currency must be a 3-letter ISO 4217 code")

        return value


# Internal only
class PaymentCreate(PaymentBase):
    subscription_id: uuid.UUID
    user_id: uuid.UUID
    payment_provider: str = Field(min_length=1, max_length=100)
    provider_transaction_id: str = Field(min_length=1, max_length=255)
    status: PaymentStatus = "pending"
    paid_at: datetime | None = None

    @field_validator("payment_provider", "provider_transaction_id")
    @classmethod
    def strip_non_blank_strings(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Field cannot be blank or whitespace only")

        return value

    @model_validator(mode="after")
    def check_paid_at(self) -> Self:
        if self.status == "successful" and self.paid_at is None:
            raise ValueError("paid_at is required for successful payments")

        if self.status in ("pending", "failed", "cancelled") and self.paid_at is not None:
            raise ValueError(
                f"paid_at must be empty when status is '{self.status}'"
            )

        return self


# Internal only
class PaymentStatusUpdate(BaseModel):
    status: PaymentStatus
    paid_at: datetime | None = None

    @model_validator(mode="after")
    def check_paid_at(self) -> Self:
        if self.status == "successful" and self.paid_at is None:
            raise ValueError("paid_at is required for successful payments")

        if self.status in ("pending", "failed", "cancelled") and self.paid_at is not None:
            raise ValueError(
                f"paid_at must be empty when status is '{self.status}'"
            )

        return self


# Client-facing
class PaymentResponse(PaymentBase):
    id: uuid.UUID
    subscription_id: uuid.UUID
    status: PaymentStatus
    paid_at: datetime | None = None
    created_at: datetime


# Admin only
class PaymentAdminResponse(PaymentResponse):
    user_id: uuid.UUID
    payment_provider: str
    provider_transaction_id: str
