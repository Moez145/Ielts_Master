import uuid
from sqlalchemy import ForeignKey
from sqlalchemy import Column,String,Boolean,DateTime,Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy import Float
from app.core.database import Base
from sqlalchemy.orm import Mapped,mapped_column

class payments(Base):
    __tablename__="payments"
    id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    subscription_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4)
    user_id:Mapped[uuid.UUID]=mapped_column(UUID(as_uuid=True),ForeignKey("users.id"),default=uuid.uuid4)
    amount: Mapped[float | None] = mapped_column(Float, nullable=True)
    currency:Mapped[str]=mapped_column(String(10),nullable=False)
    payment_provider:Mapped[str]=mapped_column(String(100),nullable=False)
    provider_transaction_id:Mapped[str]=mapped_column(String(255),nullable=False)
    status:Mapped[str]=mapped_column(String(30),nullable=False)
    paid_At:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)
    created_at:Mapped[DateTime]=mapped_column(DateTime(timezone=True),server_default=func.now(),nullable=False)    
        