import json
from app import create_app

app = create_app()
client = app.test_client()

def test_create_bug():
    response = client.post("/bugs", json={
        "title": "Login failure",
        "description": "User cannot login",
        "severity": "High"
    })
    assert response.status_code == 201


def test_get_bugs():
    response = client.get("/bugs")
    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_update_bug_status():
    response = client.put("/bugs/1", json={"status": "In Progress"})
    assert response.status_code == 200


def test_delete_bug():
    response = client.delete("/bugs/1")
    assert response.status_code == 200
