from sqlalchemy import select
from sqlalchemy.orm import selectinload

from sr.model import User, Category


class UserRepo:
    def __init__(self, db_session):
        self.session = db_session
    
    def all(self):
        stmt = select(User)
        return self.session.scalars(stmt).all()


class CategoryRepo:
    def __init__(self, db_session):
        self.session = db_session
    
    def all(self):
        stmt = select(Category)
        return self.session.scalars(stmt).all()

    def eager(self):
        stmt = select(Category).options(
            selectinload(Category.products)
        )
        return self.session.scalars(stmt).all()