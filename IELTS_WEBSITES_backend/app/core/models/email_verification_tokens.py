import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class email_verification_tokens(Base):
    __tablename__="email_verification_tokens"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),nullable=False)
    token_hash:Mapped[str]=mapped_column(String(255),unique=True)
    expires_at:Mapped[DateTime] = mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    used_at:Mapped[DateTime] = mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    created_at:Mapped[DateTime] = mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)