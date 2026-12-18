import secrets
import hashlib
from data.session_data import end_session
from data.session_data import create_session


def generate_session_token():
    return secrets.token_urlsafe(32)


def hash_session_token(token):
    return hashlib.sha256(token.encode()).hexdigest()


def start_user_session(user_type, user_id, device_info, ip_address):
    token = generate_session_token()
    token_hash = hash_session_token(token)

    if user_type == "admin":
        table_name = "admins"
        timeout_hours = 2

    elif user_type == "employee":
        table_name = "employees"
        timeout_hours = 5

    else:
        raise ValueError("Invalid user type")

    created = create_session(
        table_name,
        user_id,
        token_hash,
        device_info,
        ip_address,
        timeout_hours
    )

    if not created:
        return {
            "success": False,
            "message": "Maximum two active devices allowed."
        }

    return {
        "success": True,
        "session_token": token
    }
def logout_user(token):
    token_hash = hash_session_token(token)

    end_session(token_hash)

    return {
        "success": True,
        "message": "Logout successful"
    }