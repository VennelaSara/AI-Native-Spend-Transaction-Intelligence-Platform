from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..schemas import AIQuery, AIResponse
from ..database import get_db
from ..services.ai_insights import query_transactions_ai

router = APIRouter(prefix="/ai", tags=["AI"])

@router.post("/query", response_model=AIResponse)
def ask_ai(query: AIQuery, db: Session = Depends(get_db)):
    answer = query_transactions_ai(db, query.query)
    return {"answer": answer}
