"""Todo manager service for business logic.

This module provides the TodoManager class for managing todo operations.
"""


from src.models.task import Task
from src.services.storage import InMemStore


class TodoManager:
    """Business logic layer for todo operations.

    Provides CRUD operations with validation and error handling.
    """

    def __init__(self) -> None:
        """Initialize TodoManager with empty storage."""
        self.storage = InMemStore()

    def create_task(self, title: str, description: str = "") -> Task:
        """Create a new task.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            Created task

        Raises:
            ValueError: If title is empty or too long
        """
        task_id = self.storage.generate_id()
        task = Task(id=task_id, title=title, description=description)
        return self.storage.add(task)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks
        """
        return self.storage.get_all()

    def get_task_by_id(self, task_id: int) -> Task | None:
        """Retrieve a single task by ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task if found, None otherwise
        """
        return self.storage.get_by_id(task_id)

    def update_task(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> Task | None:
        """Update task title and/or description.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            Updated task if found, None otherwise

        Raises:
            ValueError: If title is empty or too long
        """
        updates = {}
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Title cannot be empty")
            if len(title) > 500:
                raise ValueError("Title cannot exceed 500 characters")
            updates["title"] = title
        if description is not None:
            if len(description) > 500:
                raise ValueError("Description cannot exceed 500 characters")
            updates["description"] = description

        if updates:
            return self.storage.update(task_id, **updates)
        return self.storage.get_by_id(task_id)

    def toggle_complete(self, task_id: int) -> Task | None:
        """Toggle task completion status.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Updated task if found, None otherwise
        """
        task = self.storage.get_by_id(task_id)
        if task:
            new_status = not task.is_complete
            return self.storage.update(task_id, is_complete=new_status)
        return None

    def delete_task(self, task_id: int) -> bool:
        """Delete a task.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        return self.storage.delete(task_id)
