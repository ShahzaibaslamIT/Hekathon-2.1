"""Menu display and input handling for the CLI.

This module provides functions for displaying the menu and getting user input.
"""


def display_menu() -> None:
    """Display the main menu options."""
    print("\n" + "=" * 30)
    print("=== Todo List Menu ===")
    print("=" * 30)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Edit Task")
    print("4. Mark Complete/Incomplete")
    print("5. Delete Task")
    print("6. Exit")
    print("=" * 30)


def get_menu_choice() -> str:
    """Get user's menu choice.

    Returns:
        User's input as a string
    """
    return input("\nEnter your choice (1-6): ").strip()
