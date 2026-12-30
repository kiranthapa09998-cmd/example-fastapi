from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from pydantic.types import conint


class usercreate(BaseModel):
    email: EmailStr
    password: str


class userout(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    model_config = {"from_attributes": True}

class UserLogin (BaseModel):
    email : EmailStr
    password : str

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


class Post(BaseModel):
    id: int
    created_at: datetime
    owner_id : int
    owner : userout

    model_config = {"from_attributes": True}

class PostOut(BaseModel):
    id: int
    title : str
    content : str
    created_at: datetime
    owner_id : int
    owner : userout

    model_config = {"from_attributes": True}

class PostGetOut(BaseModel):
    Post : PostOut
    votes : int

    model_config = {"from_attributes": True}


class PostCreate(PostBase):
    pass




class token ( BaseModel):
    acces_token : str
    token_type : str

class TokenData ( BaseModel):
    id : Optional[int] = None


class Vote (BaseModel):
    post_id : int
    dir: conint(le=1) 


