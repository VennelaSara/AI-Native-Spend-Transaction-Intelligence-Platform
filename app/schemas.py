from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class TransactionBase(BaseModel):
    transaction_id: str
    account: str
    type: str  # debit / credit
    amount: float
    metadata: Optional[str]

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    created_at: datetime

    class Config:
        orm_mode = True

class AIQuery(BaseModel):
    query: str

class AIResponse(BaseModel):
    answer: str
