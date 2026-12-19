
from flask import Blueprint, request, jsonify

from data_processing.auth.authorization_service import authorize_admin
from data_processing.employee.employee_service import add_employee


employee_bp = Blueprint(
    "employee",
    __name__,
    url_prefix="/api/employees"
)


@employee_bp.route("/", methods=["POST"])
def create_employee():

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_admin(token)

    if not authorization["success"]:
        return jsonify(authorization), 401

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

    status_code = 201 if result["success"] else 400

    return jsonify(result), status_code
