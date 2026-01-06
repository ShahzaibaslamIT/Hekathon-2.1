"""Task model for the todo list application.

This module defines the Task dataclass representing a single todo item.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier (auto-generated, immutable)
        title: Short description of the task (required)
        description: Detailed information about the task (optional)
        is_complete: Completion status (default: False)
    """

    id: int
    title: str
    description: str = ""
    is_complete: bool = False

    def __post_init__(self) -> None:
        """Validate task attributes after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty")
        if len(self.title) > 500:
            raise ValueError("Title cannot exceed 500 characters")
        if len(self.description) > 500:
            raise ValueError("Description cannot exceed 500 characters")
