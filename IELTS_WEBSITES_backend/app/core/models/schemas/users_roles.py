import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserRoleBase(BaseModel):
    user_id: uuid.UUID
    role_id: uuid.UUID


class UserRoleCreate(UserRoleBase):
    pass


class UserRoleResponse(UserRoleBase):
    model_config = ConfigDict(from_attributes=True)

    assigned_at: datetime