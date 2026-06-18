from fastapi import FastAPI,Depends
from database import engine , Base
from auth import get_current_user
from routers.auth import router as auth_router
from routers.users import router as user_router
from routers.posts import router as post_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(post_router)

@app.get("/")
def home():
    return{"message" : "backend is running"}



@app.get("/me")
def get_me(
    current_user = Depends(get_current_user)
):
    return{
        "id" : current_user.id,
        "name" : current_user.name,
        "email" : current_user.email 
    }