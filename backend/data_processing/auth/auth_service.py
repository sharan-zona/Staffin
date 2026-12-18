from datetime import datetime, timedelta, timezone

from data.auth_data import (
    get_admin_by_login,
    get_employee_by_login,
    update_login_security,
    reset_login_security
)

from data_processing.auth.password_service import verify_password
def is_account_locked(user):
    locked_until = user["locked_until"]

    if locked_until is None:
        return False

    now = datetime.now(timezone.utc)

    if locked_until > now:
        return True

    return False
def calculate_failed_login(attempts):
    attempts += 1

    if attempts >= 5:
        return 0, datetime.now(timezone.utc) + timedelta(minutes=30)

    return attempts, None
def admin_login(identifier, admin_id, password):
    user = get_admin_by_login(identifier, admin_id)

    if user is None:
        return {"success": False, "message": "Invalid login details"}

    if not user["is_active"]:
        return {"success": False, "message": "Account is inactive"}

    if is_account_locked(user):
        return {"success": False, "message": "Account temporarily locked"}

    if not verify_password(password, user["password_hash"]):
        attempts, locked_until = calculate_failed_login(
            user["failed_login_attempts"]
        )

        update_login_security(
            "admins",
            user["admin_id"],
            attempts,
            locked_until
        )

        if locked_until:
            return {
                "success": False,
                "message": "Too many incorrect attempts. Try again after 30 minutes."
            }

        return {
            "success": False,
            "message": "Invalid login details"
        }

    reset_login_security("admins", user["admin_id"])

    return {
        "success": True,
        "message": "Admin login successful",
        "user": {
            "admin_id": user["admin_id"],
            "admin_name": user["admin_name"],
            "username": user["username"],
            "role": user["role"]
        }
    }
def employee_login(identifier, employee_code, password):
    user = get_employee_by_login(identifier, employee_code)

    if user is None:
        return {"success": False, "message": "Invalid login details"}

    if not user["is_active"]:
        return {"success": False, "message": "Account is inactive"}

    if is_account_locked(user):
        return {"success": False, "message": "Account temporarily locked"}

    if not verify_password(password, user["password_hash"]):
        attempts, locked_until = calculate_failed_login(
            user["failed_login_attempts"]
        )

        update_login_security(
            "employees",
            user["employee_id"],
            attempts,
            locked_until
        )

        if locked_until:
            return {
                "success": False,
                "message": "Too many incorrect attempts. Try again after 30 minutes."
            }

        return {
            "success": False,
            "message": "Invalid login details"
        }

    reset_login_security("employees", user["employee_id"])

    return {
        "success": True,
        "message": "Employee login successful",
        "user": {
            "employee_id": user["employee_id"],
            "employee_code": user["employee_code"],
            "employee_name": user["employee_name"],
            "username": user["username"]
        }
    }