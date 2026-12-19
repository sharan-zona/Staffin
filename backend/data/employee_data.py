
from data.db_connection import get_db_connection
from psycopg2.extras import RealDictCursor
def create_employee(
    employee_name,
    email,
    username,
    password_hash,
    department,
    designation,
    created_by_admin_id
):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                INSERT INTO employees (
                    employee_name,
                    email,
                    username,
                    password_hash,
                    department,
                    designation,
                    created_by_admin_id
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING employee_id, employee_code,
                          employee_name, email, username,
                          department, designation
                """,
                (
                    employee_name,
                    email,
                    username,
                    password_hash,
                    department,
                    designation,
                    created_by_admin_id
                )
            )

            employee = cursor.fetchone()

        connection.commit()
        return employee

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_active_employees():
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                SELECT employee_id, employee_code, employee_name,
                       email, username, profile_picture,
                       department, designation, is_active, created_at
                FROM employees
                WHERE is_active = TRUE
                ORDER BY employee_id;
            """)

            return cursor.fetchall()

    finally:
        connection.close()


def update_employee(
    employee_id,
    employee_name,
    email,
    username,
    department,
    designation
):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                UPDATE employees
                SET employee_name = %s,
                    email = %s,
                    username = %s,
                    department = %s,
                    designation = %s
                WHERE employee_id = %s
                  AND is_active = TRUE
                RETURNING employee_id, employee_code,
                          employee_name, email, username,
                          department, designation;
            """, (
                employee_name,
                email,
                username,
                department,
                designation,
                employee_id
            ))

            employee = cursor.fetchone()

        connection.commit()
        return employee

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def deactivate_employee(employee_id):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                UPDATE employees
                SET is_active = FALSE
                WHERE employee_id = %s
                  AND is_active = TRUE
                RETURNING employee_id, employee_code,
                          employee_name, is_active;
            """, (employee_id,))

            employee = cursor.fetchone()

        connection.commit()
        return employee

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def reactivate_employee(employee_id):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                UPDATE employees
                SET is_active = TRUE
                WHERE employee_id = %s
                  AND is_active = FALSE
                RETURNING employee_id, employee_code,
                          employee_name, is_active;
            """, (employee_id,))

            employee = cursor.fetchone()

        connection.commit()
        return employee

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_employee_by_id(employee_id):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                SELECT employee_id, employee_code, employee_name,
                       email, username, department, designation,
                       is_active, profile_picture, created_at
                FROM employees
                WHERE employee_id = %s;
            """, (employee_id,))

            return cursor.fetchone()

    finally:
        connection.close()


def search_employees(search_term):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            search_pattern = f"%{search_term}%"

            cursor.execute("""
                SELECT employee_id, employee_code, employee_name,
                       email, username, department, designation,
                       is_active, profile_picture, created_at
                FROM employees
                WHERE is_active = TRUE
                  AND (
                      employee_name ILIKE %s
                      OR username ILIKE %s
                      OR department ILIKE %s
                  )
                ORDER BY employee_id;
            """, (
                search_pattern,
                search_pattern,
                search_pattern
            ))

            return cursor.fetchall()

    finally:
        connection.close()
def update_employee_profile_picture(employee_id, profile_picture):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("""
                UPDATE employees
                SET profile_picture = %s
                WHERE employee_id = %s
                  AND is_active = TRUE
                RETURNING employee_id, employee_code,
                          employee_name, profile_picture;
            """, (profile_picture, employee_id))

            employee = cursor.fetchone()

        connection.commit()
        return employee

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()