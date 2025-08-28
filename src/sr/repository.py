from sqlalchemy import select, func

from sr.model import User


class UserRepo:
    def __init__(self, db_session):
        self.session = db_session
    
    def all(self):
        stmt = select(User)
        return self.session.scalars(stmt).all()
    
    def exist(self, username):
        return self.session.query(func.count(User.id)) \
            .filter(User.username == username).scalar()
