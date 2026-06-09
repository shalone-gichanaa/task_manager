from datetime import datetime


def validate_task_title(title):
    """Validate that the task title is a non-empty string."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty. Please enter a valid title.")
    if len(title.strip()) > 100:
        raise ValueError("Task title is too long. Please keep it under 100 characters.")
    return title.strip()


def validate_task_description(description):
    """Validate that the task description is a non-empty string."""
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Task description cannot be empty. Please enter a valid description.")
    if len(description.strip()) > 500:
        raise ValueError("Task description is too long. Please keep it under 500 characters.")
    return description.strip()


def validate_due_date(due_date):
    """Validate that the due date is in YYYY-MM-DD format."""
    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date cannot be empty. Please enter a valid date.")
    if len(due_date.strip()) != 10:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-06-26).")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-06-26).")
    return due_date.strip()