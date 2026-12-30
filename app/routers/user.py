from fastapi import Depends, FastAPI, HTTPException, Response, status, APIRouter
from .. import models, schemas, utils
from ..database import SessionLocal, engine, get_db
from sqlalchemy.orm import Session

router = APIRouter( tags= ['USERS'])
@router.post(
    "/users",
    response_model=schemas.userout,
)
def user_create(
    user: schemas.usercreate,
    db: Session = Depends(get_db),
):
    hased_pass = utils.hash(user.password)
    user.password = hased_pass
    new_user = models.user(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.get("/user/{id}")
def get_user(id: int, db: Session = Depends(get_db) ):
    user = db.query(models.user).filter(models.user.id == id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_204_NO_CONTENT,
            detail=f"user with id :{id} is not available",
        )

    return user
