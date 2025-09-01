import pytest
from uuid import uuid4
from fastapi.testclient import TestClient


@pytest.fixture(autouse=True)
def clear_storage_between_tests(client: TestClient):
    yield
    client.delete("/test/clear")


def test_create_task(client: TestClient):
    task_data = {
        "title": "Тестовая задача",
        "description": "Описание задачи"
    }

    response = client.post("/tasks/", json=task_data)
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == task_data["title"]
    assert data["description"] == task_data["description"]
    assert "id" in data
    assert data["status"] == "created"


def test_create_task_invalid_data(client: TestClient):
    response = client.post("/tasks/", json={
        "title": "",
        "description": "Описание"
    })
    assert response.status_code == 422

    response = client.post("/tasks/", json={
        "title": "Заголовок"
    })
    assert response.status_code == 422


def test_get_task(client: TestClient):
    task_data = {
        "title": "Тестовая задача",
        "description": "Описание задачи"
    }
    create_response = client.post("/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == task_id
    assert data["title"] == task_data["title"]


def test_get_nonexistent_task(client: TestClient):
    fake_id = str(uuid4())
    response = client.get(f"/tasks/{fake_id}")
    assert response.status_code == 404


def test_get_all_tasks(client: TestClient):
    for i in range(3):
        client.post("/tasks/", json={
            "title": f"Задача {i+1}",
            "description": f"Описание задачи {i+1}"
        })

    response = client.get("/tasks/")
    assert response.status_code == 200

    data = response.json()
    assert data["total"] == 3
    assert len(data["tasks"]) == 3


def test_update_task(client: TestClient):
    task_data = {
        "title": "Исходная задача",
        "description": "Исходное описание"
    }
    create_response = client.post("/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    update_data = {
        "title": "Обновленная задача",
        "status": "in_progress"
    }
    response = client.put(f"/tasks/{task_id}", json=update_data)
    assert response.status_code == 200

    data = response.json()
    assert data["title"] == update_data["title"]
    assert data["description"] == task_data["description"]  # Не изменилось
    assert data["status"] == update_data["status"]


def test_delete_task(client: TestClient):
    task_data = {
        "title": "Задача для удаления",
        "description": "Описание"
    }
    create_response = client.post("/tasks/", json=task_data)
    task_id = create_response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204

    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__])