import uuid
from datetime import date, datetime, timedelta
from typing import Annotated, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator,
)

Band = Annotated[float, Field(ge=0, le=9, multiple_of=0.5)]
ExamType = Literal["academic", "general_training", "ukvi_academic", "ukvi_general_training"]

MIN_AGE_YEARS = 13


def _age(dob: date, today: date | None = None) -> int:
    today = today or date.today()
    return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))


class UserProfileBase(BaseModel):
    first_name: str | None = Field(default=None, max_length=100)
    last_name: str | None = Field(default=None, max_length=100)
    date_of_birth: date | None = None
    country: str | None = Field(default=None, max_length=100)
    native_language: str | None = Field(default=None, max_length=100)
    target_band: Band | None = None
    target_exam_date: date | None = None
    exam_type: ExamType | None = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("first_name", "last_name", "country", "native_language")
    @classmethod
    def clean_text(cls, v: str | None) -> str | None:
        if v is None:
            return v
        v = " ".join(v.split())
        return v or None

    @field_validator("date_of_birth")
    @classmethod
    def check_dob(cls, v: date | None) -> date | None:
        if v is None:
            return v
        if v > date.today():
            raise ValueError("date_of_birth cannot be in the future")
        if _age(v) < MIN_AGE_YEARS:
            raise ValueError(f"you must be at least {MIN_AGE_YEARS} years old")
        if _age(v) > 110:
            raise ValueError("date_of_birth is not plausible")
        return v

    @field_validator("target_exam_date")
    @classmethod
    def check_exam_date(cls, v: date | None) -> date | None:
        if v is None:
            return v
        if v < date.today():
            raise ValueError("target_exam_date cannot be in the past")
        if v > date.today() + timedelta(days=3 * 365):
            raise ValueError("target_exam_date is too far ahead")
        return v


# Client-facing PATCH: every field is optional and nullable (null clears a value).
# profile_picture_url is deliberately absent: it is set by the avatar upload route.
class UserProfileUpdate(UserProfileBase):
    pass


# Client-facing: the user's own profile
class UserProfileResponse(UserProfileBase):
    id: uuid.UUID
    profile_picture_url: str | None = None
    created_at: datetime
    updated_at: datetime

    @computed_field
    @property
    def full_name(self) -> str | None:
        parts = [p for p in (self.first_name, self.last_name) if p]
        return " ".join(parts) or None

    @computed_field
    @property
    def days_until_exam(self) -> int | None:
        if self.target_exam_date is None:
            return None
        return max(0, (self.target_exam_date - date.today()).days)


# What other users or public surfaces may see (for example a leaderboard): no personal data
class UserProfilePublic(BaseModel):
    display_name: str | None = None
    country: str | None = None
    profile_picture_url: str | None = None


# Internal/admin: includes the user link
class UserProfileAdminResponse(UserProfileResponse):
    user_id: uuid.UUID