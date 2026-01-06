"""Main application entry point.

This module provides the main application loop for the todo list CLI.
"""

from src.cli.commands import (
    add_task_command,
    delete_task_command,
    edit_task_command,
    toggle_complete_command,
    view_tasks_command,
)
from src.cli.menu import display_menu, get_menu_choice
from src.services.todo_manager import TodoManager


def main() -> None:
    """Run the main application loop."""
    manager = TodoManager()

    print("\n" + "=" * 50)
    print("Welcome to Todo List!")
    print("=" * 50)
    print("\n⚠️  Note: This is an in-memory application.")
    print("All data will be lost when you exit.")

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == "1":
            add_task_command(manager)
        elif choice == "2":
            view_tasks_command(manager)
        elif choice == "3":
            edit_task_command(manager)
        elif choice == "4":
            toggle_complete_command(manager)
        elif choice == "5":
            delete_task_command(manager)
        elif choice == "6":
            print("\n" + "=" * 50)
            print("Thank you for using Todo List!")
            print("All data has been cleared.")
            print("Goodbye!")
            print("=" * 50 + "\n")
            break
        else:
            print("\n✗ Error: Invalid choice. Please select 1-6")


if __name__ == "__main__":
    main()
