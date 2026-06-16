from pydantic import BaseModel

class UserCreate(BaseModel):
    name : str
    email : str
    password : str
    
class UserResponse(BaseModel):
    id : int
    name : str
    email : str
    
class UserLogin(BaseModel):
    email : str
    password : str

class UserUpdate(BaseModel):
    name : int
    
class UserLogin(BaseModel):
    email : str
    password : str
    

    