
from flask import Blueprint, request, jsonify

from data_processing.auth.auth_service import (
    admin_login,
    employee_login
)

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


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

        admin_id = data.get("admin_id")

        if not admin_id:
            return jsonify({
                "success": False,
                "message": "Admin ID is required"
            }), 400

        result = admin_login(
            identifier,
            admin_id,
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

    if not result["success"] and result["message"] == "Maximum two active devices allowed.":
        status_code = 403

    return jsonify(result), status_code
