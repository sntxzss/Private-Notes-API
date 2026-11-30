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
