import os
from openai import OpenAI
from ..config import settings
from sqlalchemy.orm import Session
from ..models import LedgerEntry

client = OpenAI(api_key=settings.OPENAI_API_KEY)

def query_transactions_ai(db: Session, query: str):
    """
    Simple RAG approach: retrieve data from DB + pass to GPT
    """
    # Retrieve all transactions as string
    txs = db.query(LedgerEntry).order_by(LedgerEntry.created_at.desc()).limit(50).all()
    tx_data = "\n".join([f"{t.created_at}: {t.account} {t.type} {t.amount}" for t in txs])

    prompt = f"""
You are a finance assistant.
Transactions:
{tx_data}

Answer the following user query:
{query}
"""

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    return response.choices[0].message.content
