from fastapi import Depends, FastAPI, HTTPException, Response, status , APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from .. import database , schemas , models , utils 
from .. import oauth2


router = APIRouter( tags= ['AUTHENTICATION'])


@router.post('/login' , response_model= schemas.token)
def login(user_credentials : OAuth2PasswordRequestForm = Depends() ,db :Session = Depends (database.get_db)):
    user = db.query(models.user).filter(models.user.email == user_credentials.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail= f" Invalid Credentials ")

    if not utils.verify(user_credentials.password ,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN , detail= f" Invalid Password ")

    acces_token = oauth2.create_acces_token(data = {"user_id" : user.id})
#create  a token
    return {"acces_token" : acces_token , "token_type" : "bearer"}