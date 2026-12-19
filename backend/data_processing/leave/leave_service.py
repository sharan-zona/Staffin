
from datetime import date

from data.leave_data import (
    create_leave_application,
    get_employee_leave_applications,
    get_all_leave_applications,
    update_leave_status,
    cancel_leave_application
)


def apply_for_leave(employee_id, start_date, end_date, reason):
    if not start_date or not end_date or not reason:
        return {
            "success": False,
            "message": "All fields are required."
        }

    try:
        start_date = date.fromisoformat(start_date)
        end_date = date.fromisoformat(end_date)
    except (ValueError, TypeError):
        return {
            "success": False,
            "message": "Invalid date format. Use YYYY-MM-DD."
        }

    if end_date < start_date:
        return {
            "success": False,
            "message": "End date cannot be before start date."
        }

    reason = reason.strip()

    if not reason:
        return {
            "success": False,
            "message": "Leave reason cannot be empty."
        }

    calculated_days = (end_date - start_date).days + 1

    leave_application = create_leave_application(
        employee_id,
        start_date,
        end_date,
        calculated_days,
        reason
    )

    return {
        "success": True,
        "message": "Leave application submitted successfully.",
        "leave_application": leave_application
    }


def fetch_employee_leave_history(employee_id):
    applications = get_employee_leave_applications(employee_id)

    return {
        "success": True,
        "leave_applications": applications
    }


def fetch_all_leave_applications():
    applications = get_all_leave_applications()

    return {
        "success": True,
        "leave_applications": applications
    }


def review_leave_application(
    leave_id,
    status,
    reviewed_by,
    admin_comment=None
):
    if status not in ("approved", "rejected"):
        return {
            "success": False,
            "message": "Status must be approved or rejected."
        }

    leave_application = update_leave_status(
        leave_id,
        status,
        reviewed_by,
        admin_comment
    )

    if leave_application is None:
        return {
            "success": False,
            "message": "Leave application not found or already reviewed."
        }

    return {
        "success": True,
        "message": f"Leave application {status} successfully.",
        "leave_application": leave_application
    }


def cancel_employee_leave(employee_id, leave_id):
    leave_application = cancel_leave_application(
        employee_id,
        leave_id
    )

    if leave_application is None:
        return {
            "success": False,
            "message": "Leave application not found or cannot be cancelled."
        }

    return {
        "success": True,
        "message": "Leave application cancelled successfully.",
        "leave_application": leave_application
    }
