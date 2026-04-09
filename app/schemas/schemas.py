from pydantic import BaseModel

class create_user(BaseModel):
    username:str
    name:str
    password: str

class login_user(BaseModel):
    username:str
    password:str

class UserResponse(BaseModel):
    id:int
    username:str
    name:str

    class Config:
        from_attributes = True

class LoginResponse(BaseModel):
    status:str
    message: str
    data:UserResponse

    