import pytest
from app import create_app
from app.services import user_service

@pytest.fixture
def client():
    app = create_app()
    user_service.users.clear()
    user_service.current_id = 1
    return app.test_client()

def test_integration_create_and_get_user(client):
    response_post = client.post("/users", json={"name": "Gilberto Satyro"})
    assert response_post.status_code == 201
    user_id = response_post.get_json()["id"]

    response_get = client.get(f"/users/{user_id}")
    assert response_get.status_code == 200
    assert response_get.get_json()["name"] == "Gilberto Satyro"

def test_integration_create_duplicate_should_respond_400(client):
    client.post("/users", json={"name": "Maylon"})
    response_duplicate = client.post("/users", json={"name": "Maylon"})
    assert response_duplicate.status_code == 400
    assert "User already exists" in response_duplicate.get_json()["error"]

def test_integration_update_user_flow(client):
    response_post = client.post("/users", json={"name": "Nome Original"})
    user_id = response_post.get_json()["id"]

    response_put = client.put(f"/users/{user_id}", json={"name": "Nome Atualizado"})
    assert response_put.status_code == 200

    response_get = client.get(f"/users/{user_id}")
    assert response_get.get_json()["name"] == "Nome Atualizado"

def test_integration_delete_user_flow(client):
    response_post = client.post("/users", json={"name": "Usuario Temporario"})
    user_id = response_post.get_json()["id"]

    response_delete = client.delete(f"/users/{user_id}")
    assert response_delete.status_code == 204

    response_get = client.get(f"/users/{user_id}")
    assert response_get.status_code == 404

def test_integration_list_multiple_users(client):
    client.post("/users", json={"name": "Aline"})
    client.post("/users", json={"name": "Beatriz"})
    client.post("/users", json={"name": "Carlos"})

    response = client.get("/users")
    assert response.status_code == 200
    assert len(response.get_json()) == 3
    
    
    
    