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


def test_exception():
    response = client.get("/exception")
    assert response.status_code == 500
    jsoned = response.json()
    assert jsoned["error"] == "server_error"


def test_validate(db_session):
    user = User(id=1, username="user1", password="password1")
    db_session.add(user)
    db_session.commit()

    response = client.post("/validate", json={"start_date": "1990-01-02", "end_date": "1990-01-01","object": {"number": "a"}})
    assert response.status_code == 400
    jsoned = response.json()
    assert jsoned["detail"]["body.object.date"] == "Field required"
    assert jsoned["detail"]["body.object.number"] == "Input should be a valid integer, unable to parse string as an integer"

    response = client.post("/validate", json={"start_date": "1990-01-02", "end_date": "1990-01-01","object": {"number": 1, "date": "1990-01-01"}, "username": "username"})
    jsoned = response.json()
    assert jsoned["detail"]["body.end_date"] == "Start date must be before to end date"

    response = client.post("/validate", json={"start_date": "1990-01-01", "end_date": "1990-01-02","object": {"number": 1, "date": "1990-01-01"}, "username": "user1"})
    jsoned = response.json()
    assert jsoned["detail"]["body.username"] == "User exists"

