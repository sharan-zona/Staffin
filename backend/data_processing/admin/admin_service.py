
from data.admin_data import create_admin
from data_processing.auth.password_service import hash_password


def add_admin(admin_name, email, username, password):

    required_fields = [
        admin_name, email, username, password
    ]

    if not all(required_fields):
        return {
            "success": False,
            "message": "All fields are required."
        }

    if len(password) < 8:
        return {
            "success": False,
            "message": "Password must contain at least 8 characters."
        }

    password_hash = hash_password(password)

    try:
        admin = create_admin(
            admin_name.strip(),
            email.strip().lower(),
            username.strip(),
            password_hash
        )

        return {
            "success": True,
            "message": "Admin created successfully.",
            "admin": dict(admin)
        }

    except Exception as error:
        print("Admin creation error:", error)

        return {
            "success": False,
            "message": "Unable to create Admin. Check whether the email or username already exists."
        }

