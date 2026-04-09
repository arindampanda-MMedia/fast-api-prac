from fastapi import FastAPI,Depends,HTTPException
import app.models.model as model
from app.db.database import engine,session
from sqlalchemy.orm import Session
from sqlalchemy import text
import app.schemas.schemas as schemas
from app.dependencies.auth import hash_password,verify_pass
from app.routers import auth,demos
from app.dependencies.get_db import get_db

app=FastAPI()
# http://127.0.0.1:8000/docs#

model.base.metadata.create_all(bind=engine)
    
@app.get("/hello")
def read_root():
    return {"Hello":"World"}

app.include_router(auth.router)
app.include_router(demos.router)
