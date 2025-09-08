from fastapi.testclient import TestClient

from main import app
from sr.model import User
from sr.security import hash_password


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_users(user1):
    response = client.get("/users")
    assert response.status_code == 200
    jsoned = response.json()
    assert len(jsoned) == 1


def test_authen(user1):
    response = client.post("/authen", json={"username": "user2", "password": "password1"})
    assert response.status_code == 400

    response = client.post("/authen", json={"username": "user1", "password": "password1"})
    assert response.status_code == 200

    response = client.post("/authen", json={"username": "user1", "password": "password2"})
    assert response.status_code == 400


def test_secure(user1):
    response = client.post("/authen", json={"username": "user1", "password": "password1"})
    assert response.status_code == 200
    token = response.json()["token"]
    response = client.get("/secure")
    assert response.status_code == 401
    response = client.get("/secure", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    response = client.get("/admin", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401


def test_admin(db_session):
    admin = User(id=1, username="admin1", password=hash_password("apassword1"), role="admin")
    db_session.add(admin)
    db_session.commit()

    response = client.post("/authen", json={"username": "admin1", "password": "apassword1"})
    token = response.json()["token"]
    response = client.get("/admin", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200

