import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class NotificationPreferenceBase(BaseModel):
    email_enabled: bool = True
    push_enabled: bool = True
    study_reminders: bool = True
    marketing_emails: bool = True

    model_config = ConfigDict(from_attributes=True)


# Client-facing PATCH
class NotificationPreferenceUpdate(BaseModel):
    email_enabled: bool | None = None
    push_enabled: bool | None = None
    study_reminders: bool | None = None
    marketing_emails: bool | None = None


# Client-facing response
class NotificationPreferenceResponse(NotificationPreferenceBase):
    id: uuid.UUID
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime
