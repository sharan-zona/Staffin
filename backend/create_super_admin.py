
from getpass import getpass

from data.db_connection import get_db_connection
from data_processing.auth.password_service import hash_password


def create_super_admin():
    print("\n--- Staffin: Initial Super Admin Setup ---\n")

    admin_name = input("Enter your name: ").strip()
    email = input("Enter email: ").strip()
    username = input("Create username: ").strip()

    password = getpass("Create password: ")
    confirm_password = getpass("Confirm password: ")

    if not all([admin_name, email, username, password]):
        print("All fields are required.")
        return

    if password != confirm_password:
        print("Passwords do not match.")
        return

    if len(password) < 8:
        print("Password must contain at least 8 characters.")
        return

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            cursor.execute(
                """
                SELECT admin_id
                FROM admins
                WHERE role = 'super_admin'
                """
            )

            if cursor.fetchone():
                print("A Super Admin already exists.")
                return

            password_hash = hash_password(password)

            cursor.execute(
                """
                INSERT INTO admins (
                    admin_name,
                    email,
                    username,
                    password_hash,
                    role
                )
                VALUES (%s, %s, %s, %s, 'super_admin')
                RETURNING admin_id
                """,
                (
                    admin_name,
                    email,
                    username,
                    password_hash
                )
            )

            admin_id = cursor.fetchone()[0]

        connection.commit()

        print("\nSuper Admin created successfully!")
        print("Admin ID:", admin_id)
        print("Username:", username)

    except Exception as error:
        connection.rollback()
        print("Could not create Super Admin:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    create_super_admin()
