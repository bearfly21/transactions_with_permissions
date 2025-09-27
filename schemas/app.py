from typing import Optional
from pydantic import BaseModel
from decimal import Decimal
from datetime import datetime
from enum import Enum

from schemas.auth_schema import UserSchema

class Type(str, Enum):
    Income = "Income"
    Expence = "Expence"

class TransactionCreate(BaseModel):
    type: str
    amount: Decimal  
    description: str


class TransactionSchema(BaseModel):
    id: int
    type: str
    amount: Decimal  
    description: str
    created_at: datetime
    user:UserSchema
