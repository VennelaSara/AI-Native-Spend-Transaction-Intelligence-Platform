from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class LedgerEntry(Base):
    __tablename__ = "ledger_entries"
    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String, index=True, nullable=False)
    account = Column(String, nullable=False)
    type = Column(String, nullable=False)  # debit / credit
    amount = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    metadata = Column(String, nullable=True)  # optional extra info

class TransactionEvent(Base):
    __tablename__ = "transaction_events"
    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String, index=True, nullable=False)
    status = Column(String, default="pending")  # pending / completed
    created_at = Column(DateTime, default=datetime.utcnow)
    processed = Column(Boolean, default=False)
