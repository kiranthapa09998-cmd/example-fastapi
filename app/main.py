
from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post, user ,auth , votes
from fastapi.middleware.cors import CORSMiddleware

# models.Base.metadata.create_all(bind=engine)
origins = ["*"]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(post.router)
app.include_router(auth.router)
app.include_router(votes.router)
# app.include_router(post.router)
# app.include_router(user.router)
# class Post(BaseModel):
#     title: str
#     content: str
#     published: bool = True
#     rating: Optional[int] = None


# class new_updates(BaseModel):
#     title: str
#     content: str
#     published: bool = True


# my_posts = [
#     {"title": "dontknow", "content": "alsodk", "published": True, "id": 1},
#     {"title": "dontknow1", "content": "also1dk", "published": False, "id": 2},
# ]

