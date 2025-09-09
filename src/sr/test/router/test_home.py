from fastapi.testclient import TestClient

from main import app
from sr.model import Category, Product, User


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_user(db_session):
    user = User(id=1, username="user1", password="password1")
    db_session.add(user)
    db_session.commit()

    response = client.get("/users")
    assert response.status_code == 200
    jsoned = response.json()
    assert len(jsoned) == 1


def test_lazy(db_session):
    product1 = Product(name="product1", description="description1")
    category1 = Category(name="category1", description="cdescription1")
    db_session.add(product1)
    db_session.add(category1)
    category1.products.append(product1)
    product2 = Product(name="product2", description="description2")
    category2 = Category(name="category2", description="cdescription2")
    db_session.add(product2)
    db_session.add(category2)
    category2.products.append(product2)
    product3 = Product(name="product3", description="description3")
    db_session.add(product3)
    category1.products.append(product3)
    category2.products.append(product3)
    db_session.commit()

    response = client.get("/lazy")
    assert response.status_code == 200
    jsoned = response.json()
    assert len(jsoned["categories"]) == 2
    assert len(jsoned["categories"][0]["products"]) == 2

    response = client.get("/eager")
    assert response.status_code == 200
    jsoned = response.json()
    assert len(jsoned["categories"]) == 2
    assert len(jsoned["categories"][0]["products"]) == 2

    response = client.get("/sql")
    assert response.status_code == 200
    jsoned = response.json()
    assert len(jsoned) == 2
