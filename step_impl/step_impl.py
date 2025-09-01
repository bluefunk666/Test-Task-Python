from getgauge.python import step, before_scenario, data_store
from fastapi.testclient import TestClient
from app.main import app


@before_scenario
def before_scenario_hook():
    data_store.scenario["client"] = TestClient(app)
    data_store.scenario["response"] = None
    data_store.scenario["task_id"] = None


@step("Создаю задачу с названием <title> и описанием <description>")
def create_task(title: str, description: str):
    client: TestClient = data_store.scenario["client"]
    response = client.post("/tasks/", json={
        "title": title,
        "description": description
    })
    data_store.scenario["response"] = response

@step("Получаю успешный ответ с кодом 201")
def check_response_status_201():
    response = data_store.scenario["response"]
    assert response.status_code == 201


@step("Получаю успешный ответ с кодом 200")
def check_response_status_200():
    response = data_store.scenario["response"]
    assert response.status_code == 200


@step("Получаю успешный ответ с кодом 204")
def check_response_status_204():
    response = data_store.scenario["response"]
    assert response.status_code == 204


@step("Ответ содержит задачу с названием <title>")
def check_task_title(title: str):
    response = data_store.scenario["response"]
    response_data = response.json()
    assert response_data["title"] == title


@step("Запоминаю ID созданной задачи")
def store_task_id():
    response = data_store.scenario["response"]
    response_data = response.json()
    data_store.scenario["task_id"] = response_data["id"]


@step("Получаю задачу по ID")
def get_task_by_id():
    client: TestClient = data_store.scenario["client"]
    task_id = data_store.scenario["task_id"]
    response = client.get(f"/tasks/{task_id}")
    data_store.scenario["response"] = response


@step("Обновляю задачу, установив статус <status>")
def update_task_status(status: str):
    client: TestClient = data_store.scenario["client"]
    task_id = data_store.scenario["task_id"]
    response = client.put(f"/tasks/{task_id}", json={
        "status": status
    })
    data_store.scenario["response"] = response


@step("Ответ содержит задачу со статусом <status>")
def check_task_status(status: str):
    response = data_store.scenario["response"]
    response_data = response.json()
    assert response_data["status"] == status


@step("Удаляю задачу по ID")
def delete_task():
    client: TestClient = data_store.scenario["client"]
    task_id = data_store.scenario["task_id"]
    response = client.delete(f"/tasks/{task_id}")
    data_store.scenario["response"] = response


@step("Попытка получить удаленную задачу возвращает ошибку 404")
def check_deleted_task():
    client: TestClient = data_store.scenario["client"]
    task_id = data_store.scenario["task_id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 404