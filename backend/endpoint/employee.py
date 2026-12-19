from flask import Blueprint, request, jsonify, current_app
from data_processing.auth.authorization_service import authorize_admin

from data_processing.employee.employee_service import (
    add_employee,
    fetch_all_active_employees,
    fetch_employee_by_id,
    edit_employee,
    deactivate_employee_account,
    reactivate_employee_account,
    search_employee_records,
    update_employee_profile
)

employee_bp = Blueprint(
    "employee",
    __name__,
    url_prefix="/api/employees"
)


# CREATE EMPLOYEE
@employee_bp.route("/", methods=["POST"])
def create_employee():

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Invalid request data."
        }), 400

    result = add_employee(
        employee_name=data.get("employee_name", ""),
        email=data.get("email", ""),
        username=data.get("username", ""),
        password=data.get("password", ""),
        department=data.get("department", ""),
        designation=data.get("designation", ""),
        created_by_admin_id=authorization["admin_id"]
    )

    return jsonify(result), 201 if result["success"] else 400


# GET ALL ACTIVE EMPLOYEES
@employee_bp.route("/", methods=["GET"])
def get_employees():

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    result = fetch_all_active_employees()

    return jsonify(result), 200 if result["success"] else 500


# SEARCH EMPLOYEES
@employee_bp.route("/search", methods=["GET"])
def search_employee_route():

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    search_term = request.args.get("q", "")

    result = search_employee_records(search_term)

    return jsonify(result), 200 if result["success"] else 400


# GET EMPLOYEE BY ID
@employee_bp.route("/<int:employee_id>", methods=["GET"])
def get_employee_route(employee_id):

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    result = fetch_employee_by_id(employee_id)

    return jsonify(result), 200 if result["success"] else 404


# UPDATE EMPLOYEE
@employee_bp.route("/<int:employee_id>", methods=["PUT"])
def update_employee_details(employee_id):

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Invalid request data."
        }), 400

    result = edit_employee(employee_id, data)

    return jsonify(result), 200 if result["success"] else 400


# DEACTIVATE EMPLOYEE
@employee_bp.route("/<int:employee_id>", methods=["DELETE"])
def deactivate_employee_route(employee_id):

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    result = deactivate_employee_account(employee_id)

    return jsonify(result), 200 if result["success"] else 404


# REACTIVATE EMPLOYEE
@employee_bp.route("/<int:employee_id>/reactivate", methods=["PUT"])
def reactivate_employee_route(employee_id):

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    result = reactivate_employee_account(employee_id)

    return jsonify(result), 200 if result["success"] else 404
