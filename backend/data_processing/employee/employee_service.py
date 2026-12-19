import os
import uuid
from werkzeug.utils import secure_filename

from data.employee_data import (
    create_employee,
    get_all_active_employees,
    update_employee,
    deactivate_employee,
    reactivate_employee,
    get_employee_by_id,
    search_employees,
    update_employee_profile_picture
)

from data_processing.auth.password_service import hash_password


def add_employee(
    employee_name,
    email,
    username,
    password,
    department,
    designation,
    created_by_admin_id
):
    required_fields = [
        employee_name,
        email,
        username,
        password,
        department,
        designation
    ]

    if not all(required_fields):
        return {
            "success": False,
            "message": "All employee fields are required."
        }

    if len(password) < 8:
        return {
            "success": False,
            "message": "Password must contain at least 8 characters."
        }

    password_hash = hash_password(password)

    try:
        employee = create_employee(
            employee_name.strip(),
            email.strip().lower(),
            username.strip(),
            password_hash,
            department.strip(),
            designation.strip(),
            created_by_admin_id
        )

        return {
            "success": True,
            "message": "Employee created successfully.",
            "employee": dict(employee)
        }

    except Exception as error:
        print("Employee creation error:", error)

        return {
            "success": False,
            "message": "Unable to create employee. Check whether the email or username already exists."
        }


def fetch_all_active_employees():
    try:
        employees = get_all_active_employees()

        return {
            "success": True,
            "employees": [dict(employee) for employee in employees]
        }

    except Exception as error:
        print("Fetch employees error:", error)

        return {
            "success": False,
            "message": "Unable to retrieve employees."
        }


def fetch_employee_by_id(employee_id):
    try:
        employee = get_employee_by_id(employee_id)

        if employee is None:
            return {
                "success": False,
                "message": "Employee not found."
            }

        return {
            "success": True,
            "employee": dict(employee)
        }

    except Exception as error:
        print("Get employee error:", error)

        return {
            "success": False,
            "message": "Unable to fetch employee."
        }


def edit_employee(employee_id, data):
    required = [
        "employee_name",
        "email",
        "username",
        "department",
        "designation"
    ]

    if not all(data.get(field) for field in required):
        return {
            "success": False,
            "message": "All employee fields are required."
        }

    try:
        employee = update_employee(
            employee_id,
            data["employee_name"].strip(),
            data["email"].strip().lower(),
            data["username"].strip(),
            data["department"].strip(),
            data["designation"].strip()
        )

        if employee is None:
            return {
                "success": False,
                "message": "Active employee not found."
            }

        return {
            "success": True,
            "message": "Employee updated successfully.",
            "employee": dict(employee)
        }

    except Exception as error:
        print("Update employee error:", error)

        return {
            "success": False,
            "message": "Unable to update employee. Check email or username."
        }


def deactivate_employee_account(employee_id):
    try:
        employee = deactivate_employee(employee_id)

        if employee is None:
            return {
                "success": False,
                "message": "Active employee not found."
            }

        return {
            "success": True,
            "message": "Employee deactivated successfully.",
            "employee": dict(employee)
        }

    except Exception as error:
        print("Deactivate employee error:", error)

        return {
            "success": False,
            "message": "Unable to deactivate employee."
        }


def reactivate_employee_account(employee_id):
    try:
        employee = reactivate_employee(employee_id)

        if employee is None:
            return {
                "success": False,
                "message": "Inactive employee not found."
            }

        return {
            "success": True,
            "message": "Employee reactivated successfully.",
            "employee": dict(employee)
        }

    except Exception as error:
        print("Reactivate employee error:", error)

        return {
            "success": False,
            "message": "Unable to reactivate employee."
        }
def search_employee_records(search_term):
    if not search_term or not search_term.strip():
        return {
            "success": False,
            "message": "Search term is required."
        }

    try:
        employees = search_employees(search_term.strip())

        return {
            "success": True,
            "employees": employees
        }

    except Exception as error:
        print("Search employees error:", error)

        return {
            "success": False,
            "message": "Unable to search employees."
        }
def update_employee_profile(employee_id, file, upload_folder):

    allowed_extensions = {"png", "jpg", "jpeg", "webp"}

    if not file or not file.filename:
        return {
            "success": False,
            "message": "Profile picture is required."
        }

    filename = secure_filename(file.filename)

    if "." not in filename:
        return {
            "success": False,
            "message": "Invalid image filename."
        }

    extension = filename.rsplit(".", 1)[1].lower()

    if extension not in allowed_extensions:
        return {
            "success": False,
            "message": "Only PNG, JPG, JPEG and WEBP images are allowed."
        }

    os.makedirs(upload_folder, exist_ok=True)

    new_filename = f"{uuid.uuid4().hex}.{extension}"
    file_path = os.path.join(upload_folder, new_filename)

    try:
        file.save(file_path)

        employee = update_employee_profile_picture(
            employee_id,
            new_filename
        )

        if employee is None:
            os.remove(file_path)

            return {
                "success": False,
                "message": "Active employee not found."
            }

        return {
            "success": True,
            "message": "Profile picture updated successfully.",
            "employee": dict(employee)
        }

    except Exception as error:
        if os.path.exists(file_path):
            os.remove(file_path)

        print("Profile picture update error:", error)

        return {
            "success": False,
            "message": "Unable to update profile picture."
        }