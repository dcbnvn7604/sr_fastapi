import pytest
from sqlalchemy.orm import Session

from sr.model import Base
from sr.database import engine


@pytest.fixture
def db_session():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
