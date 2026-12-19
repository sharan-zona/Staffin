
from data.db_connection import get_db_connection
from psycopg2.extras import RealDictCursor


def create_admin(
    admin_name,
    email,
    username,
    password_hash
):
    connection = get_db_connection()

    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(
                """
                INSERT INTO admins (
                    admin_name,
                    email,
                    username,
                    password_hash,
                    role
                )
                VALUES (%s, %s, %s, %s, 'admin')
                RETURNING admin_id, admin_name,
                          email, username, role,
                          is_active, created_at
                """,
                (
                    admin_name,
                    email,
                    username,
                    password_hash
                )
            )

            admin = cursor.fetchone()

        connection.commit()
        return admin

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
