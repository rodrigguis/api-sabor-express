class TestRegister:
    def test_register_success(self, client):
        resp = client.post(
            "/auth/register",
            json={"username": "novo_user", "password": "senha123"},
        )
        assert resp.status_code == 201
        data = resp.json()
        assert data["username"] == "novo_user"
        assert data["role"] == "user"

    def test_register_duplicate_user(self, client, registered_user):
        resp = client.post(
            "/auth/register",
            json={"username": "testuser", "password": "outra"},
        )
        assert resp.status_code == 400
        assert "já existe" in resp.json()["detail"]

    def test_register_missing_fields(self, client):
        resp = client.post("/auth/register", json={"username": "sem_senha"})
        assert resp.status_code == 422


class TestLogin:
    def test_login_success(self, client, registered_user):
        resp = client.post(
            "/auth/login",
            data={
                "username": registered_user["username"],
                "password": registered_user["password"],
            },
        )
        assert resp.status_code == 200
        data = resp.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"

    def test_login_wrong_password(self, client, registered_user):
        resp = client.post(
            "/auth/login",
            data={"username": registered_user["username"], "password": "errada"},
        )
        assert resp.status_code == 401

    def test_login_user_not_found(self, client):
        resp = client.post(
            "/auth/login",
            data={"username": "fantasma", "password": "qualquer"},
        )
        assert resp.status_code == 401
