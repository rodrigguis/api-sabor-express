import pytest

from auth.repository import (
    authenticate_user,
    create_user,
    fake_users_db,
    get_user,
)


@pytest.fixture(autouse=True)
def _clear_db():
    fake_users_db.clear()
    yield
    fake_users_db.clear()


class TestUserRepository:
    def test_create_user(self):
        user = create_user("joao", "senha123")
        assert user["username"] == "joao"
        assert user["role"] == "user"
        assert "hashed_password" in user

    def test_create_admin_user(self):
        user = create_user("admin", "admin123", role="admin")
        assert user["role"] == "admin"

    def test_get_user_exists(self):
        create_user("maria", "senha")
        user = get_user("maria")
        assert user is not None
        assert user["username"] == "maria"

    def test_get_user_not_found(self):
        assert get_user("inexistente") is None

    def test_authenticate_user_success(self):
        create_user("pedro", "minha_senha")
        user = authenticate_user("pedro", "minha_senha")
        assert user is not None
        assert user["username"] == "pedro"

    def test_authenticate_user_wrong_password(self):
        create_user("pedro", "correta")
        assert authenticate_user("pedro", "errada") is None

    def test_authenticate_user_not_found(self):
        assert authenticate_user("fantasma", "qualquer") is None
