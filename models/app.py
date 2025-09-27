from database import BaseModel
from sqlalchemy import Integer, String, ForeignKey, Enum as SQlEnum, DECIMAL, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from decimal import Decimal
from enum import Enum
from datetime import datetime



@property
def _get_user_model(self):
    from models.auth import User
    return User

class Type(Enum):
    Income = "Income"
    Expence = "Expence"

class Transaction(BaseModel):
    __tablename__ = "transactions"

    id:Mapped[int] = mapped_column(primary_key=True)
    type: Mapped[Type] = mapped_column(SQlEnum(Type))
    amount:Mapped[Decimal] = mapped_column(DECIMAL)
    description:Mapped[str] = mapped_column(String)
    created_at:Mapped[datetime] = mapped_column(DateTime, default=datetime.now())
    
    user_id:Mapped[int]= mapped_column(ForeignKey("users.id"))
    user:Mapped["User"] = relationship("User", back_populates="transactions")


