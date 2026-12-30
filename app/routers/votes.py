from fastapi import Depends, FastAPI, HTTPException, Response, status, APIRouter
from sqlalchemy.orm import Session
from .. import schemas , models , oauth2 , database , config
# from ..database import SessionLocal, engine, get_db



router = APIRouter( prefix= "/vote" , tags=['Vote'])

@router.post("/" , status_code = status.HTTP_201_CREATED)
def vote( vote : schemas.Vote , db : Session= Depends(database.get_db) , current_user : int = Depends( oauth2.get_current_user)):
    vote_query = db.query(models.vote).filter(models.vote.post_id == vote.post_id , models.vote.user_id == current_user.id)
    found_vote = vote_query.first()

    print(current_user.id)
    print ( found_vote)
    print (config.settings.database_password)
    
    if ( vote.dir ==1):
        if found_vote:
            raise HTTPException(status_code= status.HTTP_403_FORBIDDEN , detail=f"user id{current_user} has already voted on post{vote.post_id} ")
        new_vote = models.vote(user_id=current_user.id, post_id=vote.post_id)

        db.add(new_vote)
        db.commit()
        return {"votes ":"returned sucessfuly"}

    else :
        if not found_vote :
            raise HTTPException(status_code= status.HTTP_404_NOT_FOUND , detail= f"Vote doesn't exist")

        vote_query.delete(synchronize_session=False)
        db.commit()

        return {"votes" : "sucessfully deleted "}
    
        
        
        
