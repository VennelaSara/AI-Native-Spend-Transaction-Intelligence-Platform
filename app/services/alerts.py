from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from ..models import LedgerEntry

# ----------------- ALERT RULES -----------------
BUDGET_LIMITS = {
    "Food": 5000,
    "Travel": 10000,
    "Entertainment": 3000,
}

def categorize_transaction(metadata: str):
    """
    Simple function to assign category based on metadata or merchant.
    Expand this with proper mapping or ML later.
    """
    if not metadata:
        return "Other"
    metadata = metadata.lower()
    if "food" in metadata or "restaurant" in metadata:
        return "Food"
    elif "uber" in metadata or "taxi" in metadata or "flight" in metadata:
        return "Travel"
    elif "movie" in metadata or "netflix" in metadata:
        return "Entertainment"
    else:
        return "Other"

# ----------------- ALERT FUNCTIONS -----------------
def check_budget_alert(db: Session, account: str, category: str):
    """
    Checks if spending in a category exceeds budget in the current month
    """
    now = datetime.utcnow()
    month_start = datetime(now.year, now.month, 1)
    
    txs = db.query(LedgerEntry).filter(
        LedgerEntry.account == account,
        LedgerEntry.created_at >= month_start
    ).all()
    
    total_spent = sum(tx.amount for tx in txs if categorize_transaction(tx.metadata) == category and tx.type.lower() == "debit")
    
    limit = BUDGET_LIMITS.get(category, None)
    if limit and total_spent > limit:
        return True, f"Budget exceeded for {category}: spent {total_spent}, limit {limit}"
    return False, ""

def detect_anomaly(db: Session, account: str, days: int = 7):
    """
    Simple anomaly detection: flag if today's spend > 2x average of past N days
    """
    now = datetime.utcnow()
    past_date = now - timedelta(days=days)
    txs = db.query(LedgerEntry).filter(
        LedgerEntry.account == account,
        LedgerEntry.created_at >= past_date,
        LedgerEntry.type == "debit"
    ).all()
    
    if not txs:
        return False, ""
    
    total_per_day = {}
    for tx in txs:
        day = tx.created_at.date()
        total_per_day[day] = total_per_day.get(day, 0) + tx.amount
    
    avg_spent = sum(total_per_day.values()) / max(len(total_per_day), 1)
    today_spent = total_per_day.get(now.date(), 0)
    
    if today_spent > 2 * avg_spent:
        return True, f"Anomalous spending detected today: {today_spent} vs average {avg_spent:.2f}"
    
    return False, ""
