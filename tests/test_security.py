from auth.security import (
    create_access_token,
    decode_access_token,
    get_password_hash,
    verify_password,
)


class TestPasswordHashing:
    def test_hash_and_verify(self):
        password = "minha_senha_123"
        hashed = get_password_hash(password)
        assert hashed != password
        assert verify_password(password, hashed)

    def test_wrong_password(self):
        hashed = get_password_hash("correta")
        assert not verify_password("errada", hashed)

    def test_different_hashes_for_same_password(self):
        h1 = get_password_hash("mesma")
        h2 = get_password_hash("mesma")
        assert h1 != h2


class TestJWT:
    def test_create_and_decode_token(self):
        data = {"sub": "usuario", "role": "user"}
        token = create_access_token(data)
        payload = decode_access_token(token)
        assert payload is not None
        assert payload["sub"] == "usuario"
        assert payload["role"] == "user"

    def test_invalid_token_returns_none(self):
        assert decode_access_token("token.invalido.aqui") is None

    def test_token_contains_expiration(self):
        token = create_access_token({"sub": "u"})
        payload = decode_access_token(token)
        assert "exp" in payload
