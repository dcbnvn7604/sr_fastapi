from sqlalchemy import select, text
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


class RawRepo:
    def __init__(self, db_session):
        self.session = db_session
    
    def sql(self):
        sql = text("""select c.id, count(1) as count from category as c
                    join category_product as cp on c.id = cp.category_id
                    inner join product as p on p.id = cp.product_id
                    where p.name is not null
                    group by c.id""")
        result = self.session.execute(sql).all()
        return result
