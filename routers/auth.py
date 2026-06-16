from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from auth import oauth2_scheme
from database import get_db
from models import User
from schemas import UserCreate, UserResponse, UserLogin
from auth import hash_password, verify_password, create_access_token, verify_token
router = APIRouter()

@router.post("/register", response_model= UserResponse)
def register(user: UserCreate,
    db: Session = Depends(get_db)
    ):
    
    new_user = User(
        name = user.name,
        email = user.email,
        password = hash_password(user.password)
        )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

@router.post("/user-login")
def user_login(
    user: UserLogin,
    db: Session = Depends(get_db)
):
    db_user = db.query(User).filter(
        User.email == user.email
    ).first()
    
    if not db_user:
        return {"message": "User not found"}
    
    if not verify_password(
        user.password,
        db_user.password
    ):
        return{"message" : "Login failed"}
    
    access_token = create_access_token(
    data={
        "sub": db_user.email
    }
)
    return {
    "access_token": access_token,
    "token_type": "bearer"
}
    
@router.get("/profile")
def profile(
    token: str = Depends(oauth2_scheme)
):
    print(token)

    email = verify_token(token)

    if not email:
        return {"message": "Invalid token"}

    return {
        "message": "Welcome",
        "email": email
    }
    