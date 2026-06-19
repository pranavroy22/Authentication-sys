from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException
from database import get_db
from models import Post, User
from schemas import PostCreate, PostResponse , UserResponse , PostUpdate
from auth import get_current_user


router = APIRouter()

@router.post("/Create-post", response_model=PostResponse)
def create_post(
    post : PostCreate,
    db: Session = Depends(get_db),
    current_user : User = Depends(get_current_user)
):
    new_post = Post(
        title = post.title,
        content = post.content,
        user_id = current_user.id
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


@router.delete("/posts/{id}")
def delete_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = db.query(Post).filter(
        Post.id == id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    if current_user.id != post.user_id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to delete this post"
        )

    db.delete(post)
    db.commit()

    return {
        "message": "Post deleted successfully"
    }
    
    
    
@router.put("/update-post/{id}", response_model=PostResponse)
def update_post(
    id: int,
    post_data: PostUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    post = db.query(Post).filter(
        Post.id == id
    ).first()

    # Check if post exists
    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    # Authorization check
    if current_user.id != post.user_id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to update this post"
        )

    # Update fields
    post.title = post_data.title
    post.content = post_data.content

    # Save changes
    db.commit()
    db.refresh(post)

    return post