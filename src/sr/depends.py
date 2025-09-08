from typing import Annotated
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from sqlalchemy.exc import NoResultFound
from fastapi import HTTPException

from sr.database import engine
from sr.repository import UserRepo
from sr.model import User
from sr.security import verify_token


def get_db_session():
    with Session(engine) as session:
        yield session


DBSessionDep = Annotated[Session, Depends(get_db_session)]


def get_user_repo(db_session: DBSessionDep):
    return UserRepo(db_session)


UserRepoDep = Annotated[UserRepo, Depends(get_user_repo)]


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="authen")


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], user_repo: UserRepoDep):
    username = verify_token(token)
    try:
        user = user_repo.user(username)
    except NoResultFound:
        raise HTTPException(status_code=401)
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_current_admin(user: CurrentUser):
    if user.role != 'admin':
        raise HTTPException(status_code=401)
    return user


CurrentAdmin = Annotated[User, Depends(get_current_admin)]
