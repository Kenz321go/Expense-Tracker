

import hashlib
import json
import os
import re
import secrets

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, "users.json")




def _read_json(path, default):
    """Read a JSON file; return default if missing or broken."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def _write_json(path, data):
    """Write to a temp file first, then swap it in, so a crash can't wipe data."""
    temp = path + ".tmp"
    with open(temp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(temp, path)


def _hash_password(password, salt_hex):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), 100_000
    ).hex()


def _valid_username(username):
    return re.fullmatch(r"[A-Za-z0-9_]{3,15}", username) is not None


def _expenses_path(username):
    return os.path.join(BASE_DIR, f"expenses_{username.lower()}.json")




def register(username, password):
    """Create an account. Returns (True, message) or (False, reason)."""
    if not _valid_username(username):
        return False, "Username must be 3-15 letters, digits or underscores."
    if len(password) < 4:
        return False, "Password must be at least 4 characters."

    users = _read_json(USERS_FILE, {})
    key = username.lower()
    if key in users:
        return False, "That username is already taken."

    salt = secrets.token_hex(8)
    users[key] = {"salt": salt, "hash": _hash_password(password, salt)}
    _write_json(USERS_FILE, users)
    return True, "Account created."


def login(username, password):
    """True only if the username exists and the password matches."""
    users = _read_json(USERS_FILE, {})
    user = users.get(username.lower())
    if user is None:
        return False
    return secrets.compare_digest(
        user["hash"], _hash_password(password, user["salt"])
    )




def save_expenses(username, expenses):
    """Save the user's whole expense list to disk."""
    _write_json(_expenses_path(username), expenses)


def load_expenses(username):
    """Load the user's saved expenses (empty list if none yet)."""
    data = _read_json(_expenses_path(username), [])
    return data if isinstance(data, list) else []




def _ask_password():
    # Plain input() works in every console (getpass freezes in some editors).
    return input("Password: ")


def auth_menu():
    """Log in or sign up. Returns the username, or None if the user quits."""
    while True:
        print("\n===== Welcome =====")
        print("1. Log in")
        print("2. Sign up (new account)")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "3":
            return None
        if choice not in ("1", "2"):
            print("Invalid option. Please enter 1, 2 or 3.")
            continue

        username = input("Username: ").strip()
        password = _ask_password()

        if choice == "1":
            if login(username, password):
                print(f"Welcome back, {username}!")
                return username.lower()
            print("Wrong username or password.")
        else:
            ok, message = register(username, password)
            print(message)
            if ok:
                return username.lower()
