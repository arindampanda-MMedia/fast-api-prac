from sqlalchemy import Column, Integer, String
from app.db.database import base

class User(base):
    __tablename__="users"

    id=Column(Integer, primary_key=True, index=True)
    username=Column(String(150), unique=True, index=True)
    name=Column(String)
    password=Column(String)