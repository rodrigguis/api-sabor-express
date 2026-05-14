from auth.security import get_password_hash, verify_password

fake_users_db: dict[str, dict] = {}


def get_user(username: str) -> dict | None:
    return fake_users_db.get(username)


def create_user(username: str, password: str, role: str = "user") -> dict:
    hashed_password = get_password_hash(password)
    user = {
        "username": username,
        "hashed_password": hashed_password,
        "role": role,
    }
    fake_users_db[username] = user
    return user


def authenticate_user(username: str, password: str) -> dict | None:
    user = get_user(username)
    if user is None:
        return None
    if not verify_password(password, user["hashed_password"]):
        return None
    return user
