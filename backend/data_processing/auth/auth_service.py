from datetime import datetime, timedelta, timezone

from data.auth_data import (
    get_admin_by_login,
    get_employee_by_login,
    update_login_security,
    reset_login_security
)

from data_processing.auth.password_service import verify_password
def is_account_locked(user):
    locked_until = user["locked_until"]

    if locked_until is None:
        return False

    now = datetime.now(timezone.utc)

    if locked_until > now:
        return True

    return False
def calculate_failed_login(attempts):
    attempts += 1

    if attempts >= 5:
        return 0, datetime.now(timezone.utc) + timedelta(minutes=30)

    return attempts, None