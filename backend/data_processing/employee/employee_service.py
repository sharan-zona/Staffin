
from data.employee_data import create_employee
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
