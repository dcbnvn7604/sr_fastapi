from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session

from sr.database import engine
from sr.repository import UserRepo


def get_db_session():
    with Session(engine) as session:
        yield session


DBSessionDep = Annotated[Session, Depends(get_db_session)]


def get_user_repo(db_session: DBSessionDep):
    return UserRepo(db_session)


UserRepoDep = Annotated[UserRepo, Depends(get_user_repo)]
