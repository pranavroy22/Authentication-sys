from fastapi import APIRouter
from sqlalchemy.orm import Session
from schemas import UserResponse
from models import User
from database import get_db
from fastapi import APIRouter, Depends

router = APIRouter()

@router.get("/get-users", response_model=list[UserResponse])
def getuser(
    db: Session = Depends(get_db)
    ):
    users = db.query(User).all()
    return users

@router.get("/A-user/{id}", response_model=UserResponse)
def selected_user(
    id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.id == id
    ).first()
    
    return user

@router.put("/user/{id}/{new_name}", response_model=UserResponse)
def update_user(
    id: int,
    new_name : str,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.id == id,
    ).first()
    
    user.name = new_name
    db.commit()
    db.refresh(user)
    
    return user


@router.delete("/delete_user/{name}")
def del_user(
    name : str,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.name == name
    ).first()
    
    if not user:
        return {"message": "User not found"}

    db.delete(user)
    db.commit()

    return {"message": "Deleted successfully"}


