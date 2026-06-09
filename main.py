# Import functions from task_manager.task_utils package
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks
)
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date


# Define the main function
def main():
    while True:
        print("\n=============================")
        print("    Task Management System   ")
        print("=============================")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            print("\n--- Add New Task ---")
            try:
                title = input("Enter task title: ")
                validate_task_title(title)

                description = input("Enter task description: ")
                validate_task_description(description)

                due_date = input("Enter due date (YYYY-MM-DD): ")
                validate_due_date(due_date)

                add_task(title, description, due_date)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            print("\n--- All Tasks ---")
            if not tasks:
                print("No tasks available.")
            else:
                for i, task in enumerate(tasks, start=1):
                    status = "✓ Complete" if task["completed"] else "✗ Pending"
                    print(f"{i}. [{status}] {task['title']} (due: {task['due_date']})")
                try:
                    index = int(input("\nEnter task number to mark as complete: "))
                    mark_task_as_complete(index, tasks)
                except ValueError:
                    print("Invalid input. Please enter a valid task number.")

        elif choice == "3":
            view_pending_tasks(tasks)

        elif choice == "4":
            progress = calculate_progress(tasks)
            print(f"Current Progress: {progress:.1f}%")

        elif choice == "5":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()