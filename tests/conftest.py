import pytest
from fastapi.testclient import TestClient

from auth.repository import fake_users_db
from main import app


@pytest.fixture()
def client():
    fake_users_db.clear()
    with TestClient(app) as c:
        yield c


@pytest.fixture()
def registered_user(client: TestClient):
    resp = client.post(
        "/auth/register",
        json={"username": "testuser", "password": "testpass123"},
    )
    assert resp.status_code == 201
    return {"username": "testuser", "password": "testpass123"}


@pytest.fixture()
def auth_headers(client: TestClient, registered_user: dict):
    resp = client.post(
        "/auth/login",
        data={
            "username": registered_user["username"],
            "password": registered_user["password"],
        },
    )
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture()
def admin_user(client: TestClient):
    from auth.repository import create_user

    create_user("admin", "adminpass", role="admin")
    return {"username": "admin", "password": "adminpass"}


@pytest.fixture()
def admin_headers(client: TestClient, admin_user: dict):
    resp = client.post(
        "/auth/login",
        data={
            "username": admin_user["username"],
            "password": admin_user["password"],
        },
    )
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
