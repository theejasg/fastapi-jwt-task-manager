import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_full_flow():
    # Create user
    response = client.post("/users", json={
        "email": "pytest@test.com",
        "password": "123456"
    })
    assert response.status_code == 200

    # Login
    response = client.post("/login", data={
        "username": "pytest@test.com",
        "password": "123456"
    })
    assert response.status_code == 200
    token = response.json()["access_token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Create task
    response = client.post("/tasks/", json={
        "title": "Test Task",
        "description": "Testing"
    }, headers=headers)
    assert response.status_code == 200

    # Get tasks
    response = client.get("/tasks/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) == 1
