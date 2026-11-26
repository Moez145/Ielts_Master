import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column


class passage_media_assets(Base):
    __tablename__="passage_media_assests"
    passage_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),primary_key=True,default=uuid.uuid4,nullable=False)
    media_asset_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),primary_key=True,default=uuid.uuid4,nullable=False)
    purpose:Mapped[str]=mapped_column(String(50),nullable=False)
    display_order:Mapped[int]=mapped_column(Integer,nullable=False)