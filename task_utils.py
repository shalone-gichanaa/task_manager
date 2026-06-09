from datetime import datetime

# Import validation functions
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list — starts with one sample task
tasks = [
    {
        "title": "Groceries",
        "description": "Shop at Market Basket for food",
        "due_date": "2024-06-26",
        "completed": True
    }
]


def add_task(title, description, due_date):
    """Validate inputs and append a new task dictionary to the tasks list."""
    validated_title = validate_task_title(title)
    validated_description = validate_task_description(description)
    validated_due_date = validate_due_date(due_date)

    new_task = {
        "title": validated_title,
        "description": validated_description,
        "due_date": validated_due_date,
        "completed": False
    }
    tasks.append(new_task)
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    """Mark the task at the given 1-based index as complete."""
    if not isinstance(index, int) or index < 1 or index > len(tasks):
        print(f"Invalid task number. Please enter a number between 1 and {len(tasks)}.")
        return
    task = tasks[index - 1]
    task["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    """Display all tasks that have not been completed yet."""
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks. Great job staying on top of things!")
        return
    print("\n--- Pending Tasks ---")
    for i, task in enumerate(pending, start=1):
        print(f"{i}. [{task['due_date']}] {task['title']} — {task['description']}")
    print("---------------------\n")


def calculate_progress(tasks=tasks):
    """Return the percentage of completed tasks."""
    if not tasks:
        return 0.0
    completed = sum(1 for t in tasks if t["completed"])
    total = len(tasks)
    progress = (completed / total) * 100
    print(progress)
    return progress