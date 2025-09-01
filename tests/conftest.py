import pytest
from typing import Generator
from fastapi.testclient import TestClient
from app.main import app
from app.storage import InMemoryTaskStorage
from app.services import TaskService


@pytest.fixture
def client() -> Generator[TestClient, None, None]:
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def clean_storage() -> Generator[InMemoryTaskStorage, None, None]:
    storage = InMemoryTaskStorage()
    yield storage
    storage.clear()


@pytest.fixture
def task_service(clean_storage: InMemoryTaskStorage) -> TaskService:
    return TaskService(clean_storage)