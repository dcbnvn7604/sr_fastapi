from fastapi.testclient import TestClient

from main import app
from sr.model import User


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
