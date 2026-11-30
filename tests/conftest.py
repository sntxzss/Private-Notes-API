# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from app.deps import get_current_user
from app.main import app
from app.storage import reset

@pytest.fixture(autouse=True)
def reset_storage():
    reset()
    yield
    reset()

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

def as_user(client: TestClient, user: dict) -> None:
    def _override():
        return user
    client.app.dependency_overrides[get_current_user] = _override

def as_admin(client: TestClient, user: dict | None = None) -> dict:
    admin_user = user or {"id": 999, "email": "admin@test.com", "password_hash": "", "role": "admin"}
    as_user(client, admin_user)
    return admin_user