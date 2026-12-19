from flask import Blueprint, request, jsonify

from data_processing.auth.authorization_service import (
    authorize_admin,
    authorize_employee
)

from data_processing.leave.leave_service import (
    apply_for_leave,
    fetch_employee_leave_history,
    fetch_all_leave_applications,
    review_leave_application,
    cancel_employee_leave
)

leave_bp = Blueprint("leave", __name__, url_prefix="/api/leaves")


def get_token():
    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    return token

@leave_bp.route("/", methods=["POST"])
def apply_leave():
    auth_result = authorize_employee(get_token())

    if not auth_result["success"]:
        return jsonify(auth_result), 401

    data = request.get_json(silent=True) or {}

    result = apply_for_leave(
        employee_id=auth_result["employee_id"],
        start_date=data.get("start_date"),
        end_date=data.get("end_date"),
        reason=data.get("reason")
    )

    if not result["success"]:
        return jsonify(result), 400

    return jsonify(result), 201
@leave_bp.route("/my-leaves", methods=["GET"])
def get_my_leaves():
    auth_result = authorize_employee(get_token())

    if not auth_result["success"]:
        return jsonify(auth_result), 401

    result = fetch_employee_leave_history(
        auth_result["employee_id"]
    )

    return jsonify(result), 200
@leave_bp.route("/", methods=["GET"])
def get_all_leaves():
    auth_result = authorize_admin(get_token())

    if not auth_result["success"]:
        return jsonify(auth_result), 403

    result = fetch_all_leave_applications()

    return jsonify(result), 200

@leave_bp.route("/<int:leave_id>/review", methods=["PUT"])
def review_leave(leave_id):
    auth_result = authorize_admin(get_token())

    if not auth_result["success"]:
        return jsonify(auth_result), 403

    data = request.get_json(silent=True) or {}

    result = review_leave_application(
        leave_id=leave_id,
        status=data.get("status"),
        reviewed_by=auth_result["admin_id"],
        admin_comment=data.get("admin_comment")
    )

    if not result["success"]:
        return jsonify(result), 400

    return jsonify(result), 200
@leave_bp.route("/<int:leave_id>/cancel", methods=["PUT"])
def cancel_leave(leave_id):
    auth_result = authorize_employee(get_token())

    if not auth_result["success"]:
        return jsonify(auth_result), 401

    result = cancel_employee_leave(
        employee_id=auth_result["employee_id"],
        leave_id=leave_id
    )

    if not result["success"]:
        return jsonify(result), 400

    return jsonify(result), 200
