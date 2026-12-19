from data.employee_data import get_employee_by_id
from data_processing.auth.session_service import validate_session
from data.auth_data import get_admin_by_id


def authorize_admin(token):

    if not token:
        return {
            "success": False,
            "message": "Authentication token is missing."
        }

    session = validate_session(token)

    if session is None:
        return {
            "success": False,
            "message": "Invalid or expired session."
        }

    # Employees cannot access Admin operations
    if session["admin_id"] is None:
        return {
            "success": False,
            "message": "Admin access required."
        }

    admin = get_admin_by_id(session["admin_id"])

    if admin is None or not admin["is_active"]:
        return {
            "success": False,
            "message": "Admin account is inactive or unavailable."
        }

    if admin["role"] != "admin":
        return {
            "success": False,
            "message": "Only regular Admins can manage employees."
        }

    return {
        "success": True,
        "admin_id": admin["admin_id"]
    }
def authorize_super_admin(token):
    if not token:
        return {
            "success": False,
            "message": "Authentication token is missing."
        }

    session = validate_session(token)

    if session is None:
        return {
            "success": False,
            "message": "Invalid or expired session."
        }

    if session["admin_id"] is None:
        return {
            "success": False,
            "message": "Super Admin access required."
        }

    admin = get_admin_by_id(session["admin_id"])

    if admin is None or not admin["is_active"]:
        return {
            "success": False,
            "message": "Admin account is inactive or unavailable."
        }

    if admin["role"] != "super_admin":
        return {
            "success": False,
            "message": "Only the Super Admin can manage Admin accounts."
        }

    return {
        "success": True,
        "admin_id": admin["admin_id"]
    }
def authorize_employee(token):
    if not token:
        return {
            "success": False,
            "message": "Authentication token is missing."
        }

    session = validate_session(token)

    if session is None:
        return {
            "success": False,
            "message": "Invalid or expired session."
        }

    if session["employee_id"] is None:
        return {
            "success": False,
            "message": "Employee access required."
        }

    employee = get_employee_by_id(session["employee_id"])

    if employee is None or not employee["is_active"]:
        return {
            "success": False,
            "message": "Employee account is inactive or unavailable."
        }

    return {
        "success": True,
        "employee_id": employee["employee_id"]
    }
