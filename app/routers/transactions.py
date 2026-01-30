from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..schemas import TransactionCreate, TransactionResponse
from ..database import get_db
from ..services.transaction_engine import process_transaction

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.post("/", response_model=TransactionResponse)
def create_transaction(tx: TransactionCreate, db: Session = Depends(get_db)):
    entry = process_transaction(db, tx)
    return entry
