from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}


def test_create_and_list_tasks():
    # 1. Create a task
    create_response = client.post("/tasks", json={"title": "Learn DevOps"})
    assert create_response.status_code == 201
    data = create_response.json()
    assert data["title"] == "Learn DevOps"
    assert data["completed"] is False
    task_id = data["id"]

    # 2. List tasks and confirm it's there
    list_response = client.get("/tasks")
    assert list_response.status_code == 200
    tasks = list_response.json()
    assert any(t["id"] == task_id for t in tasks)

    # 3. Clean up by deleting the task
    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 204