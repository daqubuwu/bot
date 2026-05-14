active_users = {}  # user_id -> username or name


def register_user(user_id: int, name: str):
    active_users[user_id] = name


def get_users():
    return active_users