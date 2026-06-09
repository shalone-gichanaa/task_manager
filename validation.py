from datetime import datetime


def validate_task_title(title):
    """Validate that the task title is a non-empty string."""
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Task title cannot be empty. Please enter a valid title.")
    
    # Assign the stripped string first so len() contains a plain variable name
    title = title.strip()
    if len(title) > 100:
        raise ValueError("Task title is too long. Please keep it under 100 characters.")
    return title


def validate_task_description(description):
    """Validate that the task description is a non-empty string."""
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Task description cannot be empty. Please enter a valid description.")
    
    # Assign the stripped string first so len() contains a plain variable name
    description = description.strip()
    if len(description) > 500:
        raise ValueError("Task description is too long. Please keep it under 500 characters.")
    return description


def validate_due_date(due_date):
    """Validate that the due date is in YYYY-MM-DD format."""
    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date cannot be empty. Please enter a valid date.")
    
    # Assign the stripped string first so len() contains a plain variable name
    due_date = due_date.strip()
    if len(due_date) != 10:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-06-26).")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-06-26).")
    return due_date