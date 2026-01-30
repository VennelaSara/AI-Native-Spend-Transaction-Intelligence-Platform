from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import LedgerEntry
from ..services import alerts
from datetime import datetime
from typing import List, Dict

router = APIRouter(prefix="/analytics", tags=["Analytics"])

# ----------------- SPEND AGGREGATION -----------------
@router.get("/spend_by_category")
def spend_by_category(account: str, db: Session = Depends(get_db)):
    """
    Returns total spend grouped by category for the current month
    """
    now = datetime.utcnow()
    month_start = datetime(now.year, now.month, 1)
    txs = db.query(LedgerEntry).filter(
        LedgerEntry.account == account,
        LedgerEntry.created_at >= month_start,
        LedgerEntry.type == "debit"
    ).all()
    
    category_totals: Dict[str, float] = {}
    for tx in txs:
        cat = alerts.categorize_transaction(tx.metadata)
        category_totals[cat] = category_totals.get(cat, 0) + tx.amount
    
    return category_totals

@router.get("/spend_by_merchant")
def spend_by_merchant(account: str, db: Session = Depends(get_db)):
    """
    Returns total spend grouped by merchant (metadata)
    """
    now = datetime.utcnow()
    month_start = datetime(now.year, now.month, 1)
    txs = db.query(LedgerEntry).filter(
        LedgerEntry.account == account,
        LedgerEntry.created_at >= month_start,
        LedgerEntry.type == "debit"
    ).all()
    
    merchant_totals: Dict[str, float] = {}
    for tx in txs:
        merchant = tx.metadata or "Unknown"
        merchant_totals[merchant] = merchant_totals.get(merchant, 0) + tx.amount
    
    return merchant_totals

# ----------------- ALERTS API -----------------
@router.get("/alerts")
def get_alerts(account: str, db: Session = Depends(get_db)):
    """
    Returns list of active alerts for the account
    """
    alert_list: List[str] = []
    
    # Check budget alerts
    for category in ["Food", "Travel", "Entertainment"]:
        triggered, message = alerts.check_budget_alert(db, account, category)
        if triggered:
            alert_list.append(message)
    
    # Check anomalies
    triggered, message = alerts.detect_anomaly(db, account)
    if triggered:
        alert_list.append(message)
    
    return {"alerts": alert_list}
