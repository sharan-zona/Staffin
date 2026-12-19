from data.db_connection import get_db_connection
from psycopg2.extras import RealDictCursor

def create_session(
    table_name,
    user_id,
    token_hash,
    device_info,
    ip_address,
    timeout_hours
):
    if table_name not in ("admins", "employees"):
        raise ValueError("Invalid table name")

    id_column = "admin_id" if table_name == "admins" else "employee_id"

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            # Lock the account row to prevent simultaneous login races
            cursor.execute(
                f"SELECT {id_column} FROM {table_name} "
                f"WHERE {id_column} = %s FOR UPDATE",
                (user_id,)
            )

            if cursor.fetchone() is None:
                raise ValueError("Account not found")

            # Count active, non-expired sessions
            cursor.execute(
                """
                SELECT COUNT(*)
                FROM login_sessions
                WHERE (admin_id = %s OR employee_id = %s)
                  AND is_active = TRUE
                  AND expires_at > CURRENT_TIMESTAMP
                """,
                (
                    user_id if table_name == "admins" else None,
                    user_id if table_name == "employees" else None
                )
            )

            active_sessions = cursor.fetchone()[0]

            if active_sessions >= 2:
                connection.rollback()
                return False

            # Create a new session
            cursor.execute(
                f"""
                INSERT INTO login_sessions (
                    {id_column},
                    session_token_hash,
                    device_info,
                    ip_address,
                    expires_at
                )
                VALUES (
                    %s, %s, %s, %s,
                    CURRENT_TIMESTAMP + (%s * INTERVAL '1 hour')
                )
                """,
                (user_id, token_hash, device_info, ip_address, timeout_hours)
            )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
def get_session_by_token(token_hash):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                SELECT session_id, admin_id, employee_id,
                       last_activity_at, expires_at, is_active
                FROM login_sessions
                WHERE session_token_hash = %s
                  AND is_active = TRUE
                  AND expires_at > CURRENT_TIMESTAMP
                """,
                (token_hash,)
            )

            return cursor.fetchone()

    finally:
        connection.close()
def update_session_activity(session_id, timeout_hours):
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE login_sessions
                SET last_activity_at = CURRENT_TIMESTAMP,
                    expires_at = CURRENT_TIMESTAMP
                        + (%s * INTERVAL '1 hour')
                WHERE session_id = %s
                  AND is_active = TRUE
                """,
                (timeout_hours, session_id)
            )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def end_session(token_hash):
    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE login_sessions
                SET is_active = FALSE
                WHERE session_token_hash = %s
                  AND is_active = TRUE
                """,
                (token_hash,)
            )

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()