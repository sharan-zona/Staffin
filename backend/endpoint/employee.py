
from flask import (
    Blueprint,
    request,
    jsonify,
    current_app,
    send_from_directory
)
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


# COMMON ADMIN AUTHORIZATION
def verify_admin():
    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    return authorize_admin(token)


# CREATE EMPLOYEE
@employee_bp.route("/", methods=["POST"])
def create_employee():

    authorization = verify_admin()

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

    authorization = verify_admin()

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

    authorization = verify_admin()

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

    authorization = verify_admin()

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

    authorization = verify_admin()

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

    authorization = verify_admin()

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

    authorization = verify_admin()

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    result = reactivate_employee_account(employee_id)

    return jsonify(result), 200 if result["success"] else 404


# UPLOAD EMPLOYEE PROFILE PICTURE
@employee_bp.route(
    "/<int:employee_id>/profile-picture",
    methods=["POST"]
)
def upload_employee_profile_picture(employee_id):

    authorization = verify_admin()

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    profile_picture = request.files.get("profile_picture")

    result = update_employee_profile(
        employee_id,
        profile_picture,
        current_app.config["UPLOAD_FOLDER"]
    )

    if not result["success"]:
        status_code = (
            404 if "not found" in result["message"].lower()
            else 400
        )
        return jsonify(result), status_code

    return jsonify(result), 200
 # GET EMPLOYEE PROFILE PICTURE
@employee_bp.route(
    "/<int:employee_id>/profile-picture",
    methods=["GET"]
)
def get_employee_profile_picture(employee_id):

    authorization = verify_admin()

    if not authorization["success"]:
        status_code = (
            401 if "token" in authorization["message"].lower()
            or "session" in authorization["message"].lower()
            else 403
        )
        return jsonify(authorization), status_code

    result = fetch_employee_by_id(employee_id)

    if not result["success"]:
        return jsonify(result), 404

    profile_picture = result["employee"].get("profile_picture")

    if not profile_picture:
        return jsonify({
            "success": False,
            "message": "Profile picture not found."
        }), 404

    return send_from_directory(
        current_app.config["UPLOAD_FOLDER"],
        profile_picture
    )