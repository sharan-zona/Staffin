import secrets
import hashlib
from data.session_data import end_session
from data.session_data import create_session
from data.session_data import get_session_by_token, update_session_activity
from datetime import datetime, timezone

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
def validate_session(token):
    token_hash = hash_session_token(token)

    session = get_session_by_token(token_hash)

    if session is None:
        return None

    timeout_hours = 2 if session["admin_id"] is not None else 5

    if session["expires_at"] <= datetime.now(timezone.utc):
        end_session(token_hash)
        return None

    update_session_activity(
        session["session_id"],
        timeout_hours
    )

    return {
        "session_id": session["session_id"],
        "admin_id": session["admin_id"],
        "employee_id": session["employee_id"]
    }