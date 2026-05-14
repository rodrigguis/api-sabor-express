class TestHelloEndpoint:
    def test_hello_no_auth_required(self, client):
        resp = client.get("/api/hello")
        assert resp.status_code == 200
        assert resp.json() == {"Hello": "World"}


class TestRestaurantesEndpoint:
    def test_get_restaurantes_without_token(self, client):
        resp = client.get("/api/restaurantes/")
        assert resp.status_code == 401

    def test_get_restaurantes_with_invalid_token(self, client):
        resp = client.get(
            "/api/restaurantes/",
            headers={"Authorization": "Bearer token_invalido"},
        )
        assert resp.status_code == 401

    def test_get_restaurantes_with_valid_token(self, client, auth_headers):
        resp = client.get("/api/restaurantes/", headers=auth_headers)
        assert resp.status_code == 200


class TestDeleteRestaurante:
    def test_delete_without_token(self, client):
        resp = client.delete("/api/restaurantes/?restaurante=Test")
        assert resp.status_code == 401

    def test_delete_as_regular_user(self, client, auth_headers):
        resp = client.delete(
            "/api/restaurantes/?restaurante=Test",
            headers=auth_headers,
        )
        assert resp.status_code == 403

    def test_delete_as_admin(self, client, admin_headers):
        resp = client.delete(
            "/api/restaurantes/?restaurante=Test",
            headers=admin_headers,
        )
        assert resp.status_code == 200
        assert "removido com sucesso" in resp.json()["mensagem"]
