from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from auth import oauth2_scheme
from database import get_db
from models import User
from fastapi.security import OAuth2PasswordRequestForm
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
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    db_user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not db_user:
        return {"message": "User not found"}

    if not verify_password(
        form_data.password,
        db_user.password
    ):
        return {"message": "Login failed"}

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
    
#to get the details of the current user
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    email = verify_token(token)

    if not email:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized access"
        )

    return user