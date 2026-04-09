from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.dependencies.get_db import get_db

router = APIRouter()

@router.get("/test-db")
def test_db(db:Session=Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"message":"Database connection successful"}
    except Exception as e:
        return {"message":"Database connection failed","error":str(e)}
