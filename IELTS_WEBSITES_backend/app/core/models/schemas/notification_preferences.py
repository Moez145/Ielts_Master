import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class NotificationPreferenceBase(BaseModel):
    email_enabled: bool = True
    push_enabled: bool = True
    study_reminders: bool = True
    marketing_emails: bool = True

    model_config = ConfigDict(from_attributes=True)


# Client-facing PATCH: send only the toggles that changed
class NotificationPreferenceUpdate(BaseModel):
    email_enabled: bool | None = None
    push_enabled: bool | None = None
    study_reminders: bool | None = None
    marketing_emails: bool | None = None


class NotificationPreferenceResponse(NotificationPreferenceBase):
    id: uuid.UUID
    user_id: uuid.UUID
    updated_at: datetime