import re
import uuid
from datetime import datetime

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)

USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_-]{3,100}$")
RESERVED_USERNAMES = {"admin", "administrator", "root", "support", "system", "me", "null"}


def validate_username(v: str) -> str:
    v = v.strip()
    if not USERNAME_PATTERN.match(v):
        raise ValueError("Username must be 3-100 characters: letters, numbers, _ and -")
    if v.lower() in RESERVED_USERNAMES:
        raise ValueError("This username is reserved")
    return v


def validate_email(v: str) -> str:
    return v.strip().lower()


class UserBase(BaseModel):
    username: str
    email: EmailStr = Field(max_length=254)

    _check_username = field_validator("username")(validate_username)
    _normalize_email = field_validator("email", mode="after")(validate_email)


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)

    @model_validator(mode="after")
    def check_password(self):
        pw = self.password.lower()
        if pw in (self.username.lower(), self.email.split("@")[0]):
            raise ValueError("Password cannot match your username or email")
        return self


# Internal only: created by the OAuth callback after the provider's token is verified
class UserOAuthCreate(UserBase):
    provider: str
    provider_user_id: str
    is_verified: bool  # from the provider's email_verified claim


# Client-facing: profile fields only, no email, no password
class UserUpdate(BaseModel):
    username: str | None = None

    @field_validator("username")
    @classmethod
    def check_username(cls, v: str | None) -> str | None:
        return None if v is None else validate_username(v)


# Client-facing: its own endpoint, requires the current password
class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)

    @model_validator(mode="after")
    def check_different(self):
        if self.current_password == self.new_password:
            raise ValueError("New password must be different")
        return self


# Client-facing: request an email change, applied only after the link is confirmed
class EmailChangeRequest(BaseModel):
    new_email: EmailStr = Field(max_length=254)
    current_password: str = Field(min_length=1, max_length=128)

    _normalize = field_validator("new_email", mode="after")(validate_email)


# Admin: account state, never privileges
class UserAdminUpdate(BaseModel):
    username: str | None = None
    email: EmailStr | None = Field(default=None, max_length=254)
    is_active: bool | None = None
    is_verified: bool | None = None

    @field_validator("username")
    @classmethod
    def check_username(cls, v: str | None) -> str | None:
        return None if v is None else validate_username(v)

    @field_validator("email", mode="after")
    @classmethod
    def normalize(cls, v: str | None) -> str | None:
        return None if v is None else validate_email(v)


# Super-admin only, separate route, audited, with the self and last-superuser guards
class UserPrivilegeUpdate(BaseModel):
    is_superuser: bool


class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    is_active: bool
    is_verified: bool
    last_login_at: AwareDatetime | None = None
    created_at: AwareDatetime
    updated_at: AwareDatetime


class UserAdminResponse(UserResponse):
    is_superuser: bool


# For anything other users can see
class UserPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    username: str