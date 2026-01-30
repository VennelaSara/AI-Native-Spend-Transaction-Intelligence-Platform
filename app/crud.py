from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime

def create_ledger_entry(db: Session, tx: schemas.TransactionCreate):
    db_entry = models.LedgerEntry(
        transaction_id=tx.transaction_id,
        account=tx.account,
        type=tx.type,
        amount=tx.amount,
        metadata=tx.metadata,
    )
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry

def create_transaction_event(db: Session, tx_id: str):
    event = models.TransactionEvent(transaction_id=tx_id)
    db.add(event)
    db.commit()
    db.refresh(event)
    return event

def get_transactions(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.LedgerEntry).offset(skip).limit(limit).all()
