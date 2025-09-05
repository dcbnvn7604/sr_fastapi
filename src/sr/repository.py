from sqlalchemy import select

from sr.model import User


class UserRepo:
    def __init__(self, db_session):
        self.session = db_session
    
    def all(self):
        stmt = select(User)
        return self.session.scalars(stmt).all()

    def user(self, username):
        stmt = select(User).where(User.username == username)
        return self.session.execute(stmt).scalar_one()
