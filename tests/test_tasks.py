
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, get_db


# Create a separate temporary database for testing
SQLALCHEMY_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


# Use the temporary database during tests
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


# Prepare the database before each test
@pytest.fixture()
def client():
    Base.metadata.create_all(bind=test_engine)
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


# Sample task information
task_data = {
    "title": "Complete Research Chapter 1",
    "description": "Finish the introduction and background",
    "subject": "Research",
    "priority": "High",
    "status": "Pending",
    "due_date": "2026-12-25"
}


# TEST 1: CREATE a task
def test_create_task(client):
    response = client.post("/api/v1/tasks", json=task_data)

    assert response.status_code == 201
    assert response.json()["title"] == task_data["title"]


# TEST 2: READ all tasks
def test_read_tasks(client):
    client.post("/api/v1/tasks", json=task_data)

    response = client.get("/api/v1/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1


# TEST 3: UPDATE a task
def test_update_task(client):
    create_response = client.post("/api/v1/tasks", json=task_data)
    task_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/tasks/{task_id}",
        json={"status": "Completed"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Completed"


# TEST 4: DELETE a task
def test_delete_task(client):
    create_response = client.post("/api/v1/tasks", json=task_data)
    task_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted successfully"


# TEST 5: ERROR HANDLING for a missing task
def test_task_not_found(client):
    response = client.get("/api/v1/tasks/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"
