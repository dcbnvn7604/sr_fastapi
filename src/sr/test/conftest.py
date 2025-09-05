import pytest
from sqlalchemy.orm import Session

from sr.model import Base, User
from sr.database import engine
from sr.security import hash_password


@pytest.fixture
def db_session():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture
def user1(db_session):
    user = User(id=1, username="user1", password=hash_password("password1"))
    db_session.add(user)
    db_session.commit()
    return user
