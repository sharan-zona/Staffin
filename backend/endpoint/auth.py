
from flask import Blueprint, request, jsonify

from data_processing.auth.auth_service import (
    admin_login,
    employee_login
)

from data_processing.auth.session_service import (
    validate_session,
    logout_user
)

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


# LOGIN
@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Invalid request data"
        }), 400

    role = data.get("role")
    identifier = data.get("identifier")
    password = data.get("password")

    if not role or not identifier or not password:
        return jsonify({
            "success": False,
            "message": "Required login details are missing"
        }), 400

    if role == "admin":

        admin_id = str(data.get("admin_id", ""))

        if not admin_id.isdigit():
            return jsonify({
                "success": False,
                "message": "Admin ID must be numeric"
            }), 400

        result = admin_login(
            identifier,
            int(admin_id),
            password
        )

    elif role == "employee":

        employee_code = data.get("employee_code")

        if not employee_code:
            return jsonify({
                "success": False,
                "message": "Employee ID is required"
            }), 400

        result = employee_login(
            identifier,
            employee_code,
            password
        )

    else:
        return jsonify({
            "success": False,
            "message": "Invalid user role"
        }), 400

    status_code = 200 if result["success"] else 401

    if result.get("message") == "Maximum two active devices allowed.":
        status_code = 403

    return jsonify(result), status_code


# SESSION VALIDATION
@auth_bp.route("/validate", methods=["GET"])
def check_session():

    token = request.headers.get("Authorization")

    if not token:
        return jsonify({
            "success": False,
            "message": "Session token is missing"
        }), 401

    if token.startswith("Bearer "):
        token = token[7:]

    session = validate_session(token)

    if session is None:
        return jsonify({
            "success": False,
            "message": "Session expired or invalid"
        }), 401

    return jsonify({
        "success": True,
        "message": "Session is valid",
        "session": session
    }), 200


# LOGOUT
@auth_bp.route("/logout", methods=["POST"])
def logout():

    token = request.headers.get("Authorization")

    if not token:
        return jsonify({
            "success": False,
            "message": "Session token is missing"
        }), 401

    if token.startswith("Bearer "):
        token = token[7:]

    result = logout_user(token)

    return jsonify(result), 200
