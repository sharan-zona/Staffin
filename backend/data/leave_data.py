
from psycopg2.extras import RealDictCursor
from data.db_connection import get_db_connection


def create_leave_application(
    employee_id,
    start_date,
    end_date,
    calculated_days,
    reason
):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                INSERT INTO leave_applications (
                    employee_id,
                    start_date,
                    end_date,
                    calculated_days,
                    reason
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING *
                """,
                (
                    employee_id,
                    start_date,
                    end_date,
                    calculated_days,
                    reason
                )
            )

            leave_application = cursor.fetchone()

        connection.commit()
        return leave_application

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_employee_leave_applications(employee_id):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT *
                FROM leave_applications
                WHERE employee_id = %s
                ORDER BY created_at DESC
                """,
                (employee_id,)
            )

            return cursor.fetchall()

    finally:
        connection.close()
def get_all_leave_applications():
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT
                    la.*,
                    e.employee_code,
                    e.employee_name,
                    e.department,
                    e.designation
                FROM leave_applications la
                JOIN employees e
                    ON la.employee_id = e.employee_id
                ORDER BY la.created_at DESC
                """
            )

            return cursor.fetchall()

    finally:
        connection.close()

def update_leave_status(
    leave_id,
    status,
    reviewed_by,
    admin_comment=None
):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                UPDATE leave_applications
                SET
                    status = %s,
                    reviewed_by = %s,
                    admin_comment = %s,
                    decided_at = CURRENT_TIMESTAMP
                WHERE leave_id = %s
                  AND status = 'pending'
                RETURNING *
                """,
                (
                    status,
                    reviewed_by,
                    admin_comment,
                    leave_id
                )
            )

            leave_application = cursor.fetchone()

        connection.commit()
        return leave_application

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
def cancel_leave_application(employee_id, leave_id):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                UPDATE leave_applications
                SET
                    status = 'cancelled',
                    cancelled_at = CURRENT_TIMESTAMP
                WHERE leave_id = %s
                  AND employee_id = %s
                  AND status = 'pending'
                RETURNING *
                """,
                (leave_id, employee_id)
            )

            leave_application = cursor.fetchone()

        connection.commit()
        return leave_application

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
