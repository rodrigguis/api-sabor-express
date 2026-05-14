---
name: testing-auth-api
description: Test the authentication and authorization flow end-to-end for api-sabor-express. Use when verifying JWT auth, registration, login, or role-based access changes.
---

# Testing Auth & Authorization - api-sabor-express

## Prerequisites

- Python 3.11+ with dependencies installed: `pip install -r requirements.txt`
- Key dependencies: `python-jose[cryptography]`, `passlib[bcrypt]`, `bcrypt==4.0.1`, `pytest`, `httpx`
- Note: `bcrypt>=4.1` might be incompatible with `passlib 1.7.4` — pin to `4.0.1` if you see hashing errors

## Unit Tests

```bash
cd /home/ubuntu/repos/api-sabor-express
pytest -v
```

Expect 26 tests across 4 files:
- `tests/test_security.py` — password hashing, JWT creation/decoding
- `tests/test_repository.py` — user CRUD, authentication
- `tests/test_auth_routes.py` — register/login endpoints
- `tests/test_protected_routes.py` — auth-protected and admin-only routes

## Starting the Server

```bash
cd /home/ubuntu/repos/api-sabor-express
uvicorn main:app --host 0.0.0.0 --port 8000
```

Swagger UI: http://localhost:8000/docs

## End-to-End Test Flow

### 1. Public endpoint (no auth needed)
```bash
curl -s http://localhost:8000/api/hello
# Expected: {"Hello":"World"} — 200
```

### 2. Unauthenticated protected request
```bash
curl -s -w "\nHTTP_STATUS: %{http_code}" http://localhost:8000/api/restaurantes/
# Expected: 401, {"detail":"Not authenticated"}
```

### 3. Register a user
```bash
curl -s -w "\nHTTP_STATUS: %{http_code}" -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
# Expected: 201, {"username":"testuser","role":"user"}
```

### 4. Duplicate registration
```bash
curl -s -w "\nHTTP_STATUS: %{http_code}" -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
# Expected: 400, {"detail":"Usuário já existe"}
```

### 5. Login
```bash
curl -s -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=testpass123"
# Expected: 200, {"access_token":"eyJ...","token_type":"bearer"}
```

### 6. Wrong password
```bash
curl -s -w "\nHTTP_STATUS: %{http_code}" -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=wrongpassword"
# Expected: 401, {"detail":"Usuário ou senha incorretos"}
```

### 7. Access protected endpoint with token
```bash
TOKEN=$(curl -s -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=testpass123" | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")

curl -s -w "\nHTTP_STATUS: %{http_code}" http://localhost:8000/api/restaurantes/ \
  -H "Authorization: Bearer $TOKEN"
# Expected: 200 with restaurant data
```

### 8. Regular user on admin endpoint
```bash
curl -s -w "\nHTTP_STATUS: %{http_code}" -X DELETE \
  "http://localhost:8000/api/restaurantes/?restaurante=test" \
  -H "Authorization: Bearer $TOKEN"
# Expected: 403, {"detail":"Acesso permitido apenas para administradores"}
```

### 9. Admin user access
The `/auth/register` endpoint always creates users with `role="user"`. To test admin access, you need to seed an admin user. Temporarily add to `main.py`:
```python
@app.on_event("startup")
def seed_admin():
    from auth.repository import create_user, get_user
    if not get_user("admin"):
        create_user("admin", "admin123", role="admin")
```
Then restart the server and login as admin to test DELETE returns 200. **Remember to revert this change after testing.**

## Swagger UI Testing

1. Open http://localhost:8000/docs
2. Click "Authorize" button (top right)
3. Enter username/password in OAuth2PasswordBearer form
4. Click "Authorize" — should show "Authorized" status
5. Lock icons on protected endpoints should now be locked
6. Try endpoints via "Try it out" → "Execute"

## Known Issues

- `bcrypt>=4.1` may cause `password cannot be longer than 72 bytes` errors with passlib — use `bcrypt==4.0.1`
- In-memory user storage resets on server restart — all registered users are lost
- The login endpoint uses `OAuth2PasswordRequestForm` which requires `application/x-www-form-urlencoded` content type (not JSON)
