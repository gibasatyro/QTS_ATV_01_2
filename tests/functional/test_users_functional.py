import pytest
from app import create_app
from app.services import user_service


@pytest.fixture
def client():
    app = create_app()
    user_service.users.clear()
    user_service.current_id = 1
    return app.test_client()


def test_user_complete_lifecycle_flow(client):
    response_post = client.post("/users", json={"name": "Gilberto"})
    assert response_post.status_code == 201
    user_id = response_post.get_json()["id"]

    response_get = client.get(f"/users/{user_id}")
    assert response_get.status_code == 200
    assert response_get.get_json()["name"] == "Gilberto"

    response_put = client.put(f"/users/{user_id}", json={"name": "Gilberto Satyro"})
    assert response_put.status_code == 200
    assert response_put.get_json()["name"] == "Gilberto Satyro"

    response_delete = client.delete(f"/users/{user_id}")
    assert response_delete.status_code == 204

    response_check = client.get(f"/users/{user_id}")
    assert response_check.status_code == 404


def test_functional_error_scenarios_flow(client):
    response_empty = client.post("/users", json={})
    assert response_empty.status_code == 400

    response_duplicate_first = client.post("/users", json={"name": "Maylon"})
    assert response_duplicate_first.status_code == 201
    response_duplicate_second = client.post("/users", json={"name": "Maylon"})
    assert response_duplicate_second.status_code == 400

    response_get_invalid = client.get("/users/999")
    assert response_get_invalid.status_code == 404


def test_functional_multi_user_persistence_flow(client):
    client.post("/users", json={"name": "Carlos"})
    client.post("/users", json={"name": "Ana"})

    response_list = client.get("/users")
    assert response_list.status_code == 200
    data = response_list.get_json()
    assert len(data) == 2
    assert data[0]["name"] == "Carlos"
    assert data[1]["name"] == "Ana"
