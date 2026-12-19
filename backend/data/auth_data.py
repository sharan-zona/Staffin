from psycopg2.extras import RealDictCursor
from data.db_connection import get_db_connection


def get_admin_by_login(identifier, admin_id):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT admin_id, admin_name, username, email,
                       password_hash, role, is_active,
                       failed_login_attempts, locked_until
                FROM admins
                WHERE (username = %s OR email = %s)
                  AND admin_id = %s
                """,
                (identifier, identifier, admin_id)
            )

            return cursor.fetchone()

    finally:
        connection.close()


def get_employee_by_login(identifier, employee_code):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT employee_id, employee_name, employee_code,
                       username, email, password_hash, is_active,
                       failed_login_attempts, locked_until
                FROM employees
                WHERE (username = %s OR email = %s)
                  AND employee_code = %s
                """,
                (identifier, identifier, employee_code)
            )

            return cursor.fetchone()

    finally:
        connection.close()
def update_login_security(table_name, user_id, attempts, locked_until):
    if table_name not in ("admins", "employees"):
        raise ValueError("Invalid table name")

    id_column = "admin_id" if table_name == "admins" else "employee_id"

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                f"""
                UPDATE {table_name}
                SET failed_login_attempts = %s,
                    locked_until = %s
                WHERE {id_column} = %s
                """,
                (attempts, locked_until, user_id)
            )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
def reset_login_security(table_name, user_id):
    if table_name not in ("admins", "employees"):
        raise ValueError("Invalid table name")

    id_column = "admin_id" if table_name == "admins" else "employee_id"

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                f"""
                UPDATE {table_name}
                SET failed_login_attempts = 0,
                    locked_until = NULL
                WHERE {id_column} = %s
                """,
                (user_id,)
            )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
def get_admin_by_id(admin_id):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT admin_id, admin_name, username,
                       email, role, is_active
                FROM admins
                WHERE admin_id = %s
                """,
                (admin_id,)
            )

            return cursor.fetchone()

    finally:
        connection.close()
