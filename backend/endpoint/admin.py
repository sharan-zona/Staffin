from flask import Blueprint, request, jsonify

from data_processing.auth.authorization_service import authorize_super_admin
from data_processing.admin.admin_service import add_admin


admin_bp = Blueprint("admin", __name__, url_prefix="/api/admins")


@admin_bp.route("/", methods=["POST"])
def create_admin():

    token = request.headers.get("Authorization", "")

    if token.startswith("Bearer "):
        token = token[7:]

    authorization = authorize_super_admin(token)

    if not authorization["success"]:
        status_code = 401 if "token" in authorization["message"].lower() or "session" in authorization["message"].lower() else 403
        return jsonify(authorization), status_code

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "success": False,
            "message": "Invalid request data."
        }), 400

    result = add_admin(
        admin_name=data.get("admin_name", ""),
        email=data.get("email", ""),
        username=data.get("username", ""),
        password=data.get("password", "")
    )

    status_code = 201 if result["success"] else 400

    return jsonify(result), status_code
