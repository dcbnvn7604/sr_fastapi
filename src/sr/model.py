from sqlalchemy import String, Table, ForeignKey, Column, Integer
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(30), unique=True)
    password: Mapped[str] = mapped_column(String(100))
    role: Mapped[str] = mapped_column(String(30), default="user")


category_product = Table(
    'category_product',
    Base.metadata,
    Column('category_id', Integer, ForeignKey('category.id'), primary_key=True),
    Column('product_id', Integer, ForeignKey('product.id'), primary_key=True),
)


class Category(Base):
    __tablename__ = "category"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(30))
    products = relationship(
        "Product",
        category_product,
        back_populates="categoryies"
    )


class Product(Base):
    __tablename__ = "product"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    description: Mapped[str] = mapped_column(String(30))
    categoryies = relationship(
        "Category",
        category_product,
        back_populates="products"
    )
