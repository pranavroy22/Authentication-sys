from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException
from database import get_db
from models import Post
from schemas import PostCreate, PostResponse , UserResponse

router = APIRouter()

@router.post("/Create-post", response_model=PostResponse)
def create_post(
    post : PostCreate,
    db: Session = Depends(get_db)
):
    new_post = Post(
        title = post.title,
        content = post.content,
        user_id = post.user_id
    )
    
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    
    return new_post

@router.get("/posts", response_model=list[PostResponse])
def Allpost(
    db:Session = Depends(get_db)
):
    posts = db.query(Post).all()
    
    return posts

@router.get("/user_posts/{id}/posts", response_model=list[PostResponse])
def user_post(
    id : int,
    db:Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.id == id
    ).first()
    
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    
    return user.posts


@router.get("/post/{id}/owner", response_model=UserResponse)
def get_post_owner(
    id: int,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == id
    ).first()
    
    if not post:
        raise HTTPException(
            status_code=404,
            detail="Not found"
        )
        
    return post.owner