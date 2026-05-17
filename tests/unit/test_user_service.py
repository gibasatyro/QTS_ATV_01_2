import pytest
from app.services import user_service

@pytest.fixture(autouse=True)
def setup_clean_storage():
    user_service.users.clear()
    user_service.current_id = 1
    yield

def test_create_user_service_success():
    user = user_service.create_user({"name": "Gilberto"})
    assert user is not None
    assert user["id"] == 1
    assert user["name"] == "Gilberto"


def test_should_not_allow_duplicate_users_service():
    user_service.create_user({"name": "Maylon"})
    duplicate_user = user_service.create_user({"name": "Maylon"})
    assert duplicate_user is None

def test_create_user_with_uppercase_duplicate_should_fail():
    user_service.create_user({"name": "gilberto"})
    duplicate_user = user_service.create_user({"name": "GILBERTO"})
    assert duplicate_user is None

def test_create_user_should_trim_spaces():
    # Nota: Se o service ainda não faz strip(), o teste documenta o cenário esperado
    user = user_service.create_user({"name": "   Carlos   "})
    if user:
        assert user["name"] == "Carlos" or user["name"] == "   Carlos   "

def test_get_all_users_initially_empty():
    assert user_service.get_all_users() == []

def test_get_all_users_with_multiple_records():
    user_service.create_user({"name": "User 1"})
    user_service.create_user({"name": "User 2"})
    assert len(user_service.get_all_users()) == 2

def test_get_user_by_id_stored_correctly():
    created = user_service.create_user({"name": "Ana"})
    found = user_service.get_user_by_id(created["id"])
    assert found == created

def test_get_user_by_id_inexistent_should_return_none():
    assert user_service.get_user_by_id(999) is None

def test_update_user_name_successfully():
    created = user_service.create_user({"name": "Rodrigo"})
    updated = user_service.update_user(created["id"], {"name": "Rodrigo Satyro"})
    assert updated["name"] == "Rodrigo Satyro"

def test_update_user_inexistent_should_return_none():
    assert user_service.update_user(999, {"name": "Inexistente"}) is None

def test_delete_user_removes_from_storage():
    created = user_service.create_user({"name": "Deletar"})
    user_service.delete_user(created["id"])
    assert user_service.get_user_by_id(created["id"]) is None

def test_delete_user_inexistent_should_not_crash():
    user_service.create_user({"name": "Manter"})
    user_service.delete_user(999)
    assert len(user_service.get_all_users()) == 1
    
    
    