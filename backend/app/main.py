from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db
from app.routers import subscriptions, users

app = FastAPI(title="Subscription Tracker API")

app.include_router(users.router)
app.include_router(subscriptions.router)
@app.get("/")
def root():
    return {"message": "Subscription Tracker API. See /docs for the endpoints."}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/db-check")
def db_check(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT 1")).scalar()
    return {"database": "connected", "result": result}