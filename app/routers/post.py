from fastapi import Depends, FastAPI, HTTPException, Response, status, APIRouter
from ..database import SessionLocal, engine, get_db
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from .. import models, schemas, utils
from .. import oauth2
from sqlalchemy import func
# def find_post(id):
#     for p in my_posts:
#         if p["id"] == id:
#             return p
#     return None


# def delete_posts_list(id):
#     i = 0
#     for p in my_posts:
#         i = i + 1
#         if p["id"] == id:
#             return i - 1

router = APIRouter(tags=["Post"])


@router.get("/")
async def root():
    return {"message": "Welcome to my api webslate"}

#  response_model=list[schemas.PostOut]
@router.get("/posts" , response_model=list[schemas.PostGetOut])
def get_posts(
    db: Session = Depends(get_db),
    current_user: schemas.TokenData = Depends(oauth2.get_current_user),
    limit: int = 10,
    skip: int = 0,
    search: Optional[str] = "",
):
    # cursor.execute(""" SELECT * FROM posts """)
    # posts = cursor.fetchall()
    print(limit)
    print(search)
    posts = (
        db.query(models.Post)
        .filter(models.Post.title.contains(search))
        .limit(limit)
        .offset(skip)
        .all()
    )

    result = (
        db.query(models.Post , func.count(models.vote.post_id).label("votes"))
        .join(models.vote, models.vote.post_id == models.Post.id, isouter=True)
        .group_by(models.Post.id).all()
    )
    print(result)
    return result
    return [
    {"post": post, "votes": votes}
    for post, votes in result
]


@router.post("/posts")
def create_posts(
    post: schemas.PostCreate,
    db: Session = Depends(get_db),
    current_user: schemas.TokenData = Depends(oauth2.get_current_user),
):
    user_id = current_user.id

    print(user_id)

    new_post = models.Post(owner_id=current_user.id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


# @router.post("/posts")
# def create_posts(
#     post: schemas.PostCreate,
#     db: Session = Depends(get_db),
#     user_id: int = Depends(oauth2.get_current_user),
# ):
# cursor.execute(
#     """ INSERT INTO posts(title ,content,published) VALUES (%s,%s,%s) RETURNING * """,
#     (post.title, post.content, post.published),
# )
# new_posts = cursor.fetchone()
# conn.commit()
# print(user_id)
# new_post = models.Post(**post.dict())
# db.add(new_post)
# db.commit()
# db.refresh(new_post)
# return new_post


@router.get("/posts/{id}", response_model=schemas.Post)
def get_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: schemas.TokenData = Depends(oauth2.get_current_user),
):
    # cursor.execute(""" SELECT * FROM posts WHERE id = %s """, (str(id),))
    # read_post = cursor.fetchone()
    # if not read_post:
    #     response.status_code = 404
    #     print("haha id not available")
    post = db.query(models.Post).filter(models.Post.owner_id == current_user.id).first()
    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with id {id} doesn't exist",
        )
    return post


@router.delete("/posts/{id}")
def delete_posts(
    id: int,
    db: Session = Depends(get_db),
    current_user: schemas.TokenData = Depends(oauth2.get_current_user),
):
    # cursor.execute(""" DELETE FROM posts WHERE id = %s RETURNING * """, (str(id),))
    # deleted_posts = cursor.fetchone()
    # conn.commit()
    post_query = db.query(models.Post).filter(models.Post.owner_id == current_user.id)
    post = post_query.first()

    # Make sure this 'not' check is here and the raise is indented underneath it
    if post == None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id {id} doesn't exist",
        )

    if post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"post with id {id} doesn't matched",
        )

    post_query.delete(synchronize_session=False)
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/posts/{id}")
def update_post(
    id: int,
    updates: schemas.PostCreate,
    db: Session = Depends(get_db),
    current_user: schemas.TokenData = Depends(oauth2.get_current_user),
):
    # cursor.execute(
    #     """ UPDATE posts SET title = %s,content =%s , published = %s WHERE id = %s RETURNING *""",
    #     (
    #         updates.title,
    #         updates.content,
    #         updates.published,
    #         str(id),
    #     ),
    # )
    # updated_posts = cursor.fetchone()
    # conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id {id} doesn't exist",
        )

    if post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"post with id {id} doesn't matched",
        )

    post.title = updates.title
    post.content = updates.content
    post.published = updates.published

    db.commit()
    db.refresh(post)
    return post
