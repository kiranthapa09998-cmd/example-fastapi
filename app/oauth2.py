from jose import JWTError, jwt
from datetime import datetime, timedelta, timezone
from . import schemas
from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.security import OAuth2PasswordBearer
from .config import settings

# secret_key
# algorithym like HS250
# expiration time

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
Secret_Key = settings.secret_key
ALGORITHM = settings.algorithm
ACCES_TOKEN_EXPIRE_MINUTES = settings.acess_token_expire_minutes


# def create_acces_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.now(timezone.utc) + timedelta(minutes=ACCES_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": int(expire.timestamp())})
#     encoded_JWT = jwt.encode(to_encode, Secret_Key, algorithm=ALGORITHM)
#     return encoded_JWT


def create_acces_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCES_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": int(expire.timestamp())})

    encoded_JWT = jwt.encode(
        to_encode,
        Secret_Key,
        algorithm=ALGORITHM
    )

    return encoded_JWT


# def verify_acces_token(token: str, credentials_exception: str):
#     try:
#         payload = jwt.decode(token, Secret_Key, algorithms=[ALGORITHM])
#         id: str = payload.get("user_id")

#         if not id:
#             raise credentials_exception
#         token_data = schemas.TokenData(id=id)

#     except JWTError:
#         raise credentials_exception
#     return token_data


def verify_access_token(token: str, credentials_exception: HTTPException):

    try:
        payload = jwt.decode(
            token,
            Secret_Key,
            algorithms=[ALGORITHM]
        )

        # print("JWT PAYLOAD:", payload)

        id = payload.get("user_id")

        if id is None:
            print("ERROR: user_id is missing from token")
            raise credentials_exception

        token_data = schemas.TokenData(id=id)

    except JWTError as e:
        # print("JWT DECODE ERROR:", repr(e))
        raise credentials_exception

    return token_data


def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials ",
        headers={"WWW-Authenticate": "Bearer"},
    )
    return verify_access_token(token, credentials_exception)
