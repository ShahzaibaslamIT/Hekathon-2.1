"""CLI command implementations.

This module provides command functions for each menu option.
"""

from src.services.todo_manager import TodoManager


def add_task_command(manager: TodoManager) -> None:
    """Add a new task.

    Args:
        manager: TodoManager instance
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()

    # T013: Error handling for empty title
    if not title:
        print("\n✗ Error: Title cannot be empty")
        return

    description = input("Enter task description (optional): ").strip()

    try:
        task = manager.create_task(title, description)
        print("\n✓ Task created successfully!")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        if task.description:
            print(f"  Description: {task.description}")
        print("  Status: Incomplete")
    except ValueError as e:
        print(f"\n✗ Error: {e}")


def view_tasks_command(manager: TodoManager) -> None:
    """View all tasks.

    Args:
        manager: TodoManager instance
    """
    print("\n" + "=" * 50)
    print("=== Your Tasks ===")
    print("=" * 50)

    tasks = manager.get_all_tasks()

    # T014: Empty list message
    if not tasks:
        print("\nNo tasks found. Add your first task to get started!")
        print("=" * 50)
        return

    for task in tasks:
        status = "[x]" if task.is_complete else "[ ]"
        print(f"\n{status} ID: {task.id} - {task.title}")
        if task.description:
            print(f"    Description: {task.description}")

    complete_count = sum(1 for t in tasks if t.is_complete)
    incomplete_count = len(tasks) - complete_count
    print(f"\nTotal tasks: {len(tasks)} ({complete_count} complete, {incomplete_count} incomplete)")
    print("=" * 50)


def toggle_complete_command(manager: TodoManager) -> None:
    """Toggle task completion status.

    Args:
        manager: TodoManager instance
    """
    print("\n--- Mark Task Complete/Incomplete ---")
    try:
        task_id = int(input("Enter task ID: ").strip())
        task = manager.toggle_complete(task_id)

        if task:
            status = "complete" if task.is_complete else "incomplete"
            status_symbol = "[x]" if task.is_complete else "[ ]"
            print(f"\n✓ Task marked as {status}!")
            print(f"  ID: {task.id}")
            print(f"  Title: {task.title}")
            print(f"  Status: {status_symbol} {status.capitalize()}")
        else:
            print(f"\n✗ Error: Task with ID {task_id} not found")
    except ValueError:
        print("\n✗ Error: Please enter a valid number")


def edit_task_command(manager: TodoManager) -> None:
    """Edit task title and/or description.

    Args:
        manager: TodoManager instance
    """
    print("\n--- Edit Task ---")
    try:
        task_id = int(input("Enter task ID to edit: ").strip())
        task = manager.get_task_by_id(task_id)

        if not task:
            print(f"\n✗ Error: Task with ID {task_id} not found")
            return

        print("\nCurrent task:")
        print(f"  Title: {task.title}")
        print(f"  Description: {task.description}")

        print("\nEnter new values (or press Enter to keep current):")
        new_title = input(f"New title [{task.title}]: ").strip()
        new_description = input(f"New description [{task.description}]: ").strip()

        # Keep current values if user pressed Enter
        if not new_title:
            new_title = None
        if not new_description and new_description != task.description:
            new_description = None

        # Check for empty title
        if new_title is not None and not new_title:
            print("\n✗ Error: Title cannot be empty")
            return

        try:
            updated_task = manager.update_task(task_id, new_title, new_description)
            if updated_task:
                print("\n✓ Task updated successfully!")
                print(f"  ID: {updated_task.id}")
                print(f"  Title: {updated_task.title}")
                print(f"  Description: {updated_task.description}")
        except ValueError as e:
            print(f"\n✗ Error: {e}")
    except ValueError:
        print("\n✗ Error: Please enter a valid number")


def delete_task_command(manager: TodoManager) -> None:
    """Delete a task.

    Args:
        manager: TodoManager instance
    """
    print("\n--- Delete Task ---")
    try:
        task_id = int(input("Enter task ID to delete: ").strip())
        task = manager.get_task_by_id(task_id)

        if not task:
            print(f"\n✗ Error: Task with ID {task_id} not found")
            return

        print("\nAre you sure you want to delete this task?")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")

        confirmation = input("\nType 'yes' to confirm: ").strip().lower()

        if confirmation == "yes":
            if manager.delete_task(task_id):
                print("\n✓ Task deleted successfully!")
            else:
                print("\n✗ Error: Failed to delete task")
        else:
            print("\n✗ Deletion cancelled")
    except ValueError:
        print("\n✗ Error: Please enter a valid number")
