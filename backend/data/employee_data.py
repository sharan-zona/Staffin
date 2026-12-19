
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
