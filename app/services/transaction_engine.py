from sqlalchemy.orm import Session
from ..crud import create_ledger_entry, create_transaction_event
from ..schemas import TransactionCreate

def process_transaction(db: Session, tx: TransactionCreate):
    """
    Implements double-entry ledger + idempotency
    """
    # Create transaction event
    event = create_transaction_event(db, tx.transaction_id)

    # Check if transaction already processed (idempotency)
    if event.processed:
        return {"status": "already_processed"}

    # Debit / Credit Ledger
    entry = create_ledger_entry(db, tx)

    # Mark event as processed
    event.processed = True
    db.commit()

    return entry
