from pydantic import BaseModel

class UserCreate(BaseModel):
    name : str
    email : str
    password : str
    phone : str | None = None
    
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str | None = None

    class Config:
        from_attributes = True
    
class UserLogin(BaseModel):
    email : str
    password : str

class UserUpdate(BaseModel):
    name : int
    
class UserLogin(BaseModel):
    email : str
    password : str
    
class PostCreate(BaseModel):
    title: str
    content : str
    
class PostResponse(BaseModel):
    id : int
    title : str
    content : str
    user_id : int
    
    class config:
        from_attributes = True
    
class PostUpdate(BaseModel):
    title: str
    content: str