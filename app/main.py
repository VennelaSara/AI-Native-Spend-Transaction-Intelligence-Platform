from fastapi import FastAPI
from app.routers import transactions, ai
from app.database import Base, engine

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Spend & Transaction Intelligence",
    description="Fintech-grade transaction processing + AI insights",
    version="1.0.0"
)

# Include routers
app.include_router(transactions.router)
app.include_router(ai.router)
