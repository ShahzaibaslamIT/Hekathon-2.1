"""In-memory storage for tasks.

This module provides the InMemStore class for managing tasks in memory.
"""

from copy import deepcopy

from src.models.task import Task


class InMemStore:
    """In-memory storage for tasks using a Python list.

    Provides CRUD operations and automatic ID generation.
    Thread-safe for single-threaded CLI application.
    """

    def __init__(self) -> None:
        """Initialize empty storage."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """Add a new task to storage.

        Args:
            task: Task object to add

        Returns:
            Copy of the added task
        """
        self._tasks.append(task)
        return deepcopy(task)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of task copies
        """
        return [deepcopy(task) for task in self._tasks]

    def get_by_id(self, task_id: int) -> Task | None:
        """Find task by ID.

        Args:
            task_id: ID of the task to find

        Returns:
            Copy of the task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return deepcopy(task)
        return None

    def update(self, task_id: int, **updates) -> Task | None:
        """Update task fields by ID.

        Args:
            task_id: ID of the task to update
            **updates: Field names and new values

        Returns:
            Copy of updated task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                for key, value in updates.items():
                    if hasattr(task, key) and key != "id":
                        setattr(task, key, value)
                return deepcopy(task)
        return None

    def delete(self, task_id: int) -> bool:
        """Remove task from storage.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                return True
        return False

    def generate_id(self) -> int:
        """Generate next unique ID.

        Returns:
            Next available ID
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id
