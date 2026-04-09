from fastapi import APIRouter, Depends, HTTPException
import app.models.model as model
from sqlalchemy.orm import Session
import app.schemas.schemas as schemas
from app.dependencies.auth import hash_password, verify_pass
from app.dependencies.get_db import get_db

router = APIRouter()

@router.post("/user")
def create_user(user: schemas.create_user, db: Session = Depends(get_db)):
    existing_user = db.query(model.User).filter(model.User.username == user.username).first()
    print(existing_user)

    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    new_user = model.User(
        username=user.username,
        name=user.name,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"User": new_user, "message": "User Created!"}

@router.post("/login", response_model=schemas.LoginResponse)
def login(user: schemas.login_user, db: Session = Depends(get_db)):
    existing_user = db.query(model.User).filter(model.User.username == user.username).first()

    if not existing_user:
        raise HTTPException(status_code=404, detail="Invalid username or password")
    
    if not verify_pass(user.password, existing_user.password):
        raise HTTPException(status_code=400, detail="Invalid Credentials!")

    return {
        "status": "success",
        "message": "Login successful",
        "data": existing_user
    }
