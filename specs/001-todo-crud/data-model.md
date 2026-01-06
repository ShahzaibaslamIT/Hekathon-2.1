# Data Model: In-Memory Todo List

**Feature**: 001-todo-crud
**Date**: 2026-01-06
**Purpose**: Define data structures and storage mechanisms for the todo list application

## Overview

This document defines the data model for the in-memory todo list application. The model consists of a single entity (Task) and an in-memory storage mechanism (InMemStore) that manages a collection of tasks.

## Entities

### Task

Represents a single todo item with a unique identifier, descriptive information, and completion status.

**Attributes**:

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `id` | `int` | Yes | Auto-generated | Unique identifier for the task (sequential, starting from 1) |
| `title` | `str` | Yes | - | Short description of what needs to be done (max 500 chars) |
| `description` | `str` | No | `""` | Detailed information about the task (max 500 chars) |
| `is_complete` | `bool` | No | `False` | Indicates whether the task has been completed |

**Constraints**:
- `id` must be unique and immutable once assigned
- `id` must be a positive integer (≥ 1)
- `title` cannot be empty (minimum 1 character)
- `title` and `description` should be limited to 500 characters each
- `is_complete` can only be `True` or `False`

**State Transitions**:
```
[Created] → is_complete = False
    ↓
[Incomplete] ⟷ [Complete]
    ↓
[Deleted] (removed from storage)
```

**Python Implementation**:
```python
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
```

**Example Instances**:

```python
# Minimal task (title only)
task1 = Task(id=1, title="Buy groceries")

# Complete task with description
task2 = Task(
    id=2,
    title="Write project documentation",
    description="Complete the README and API docs",
    is_complete=False
)

# Completed task
task3 = Task(
    id=3,
    title="Review pull request",
    description="Review PR #42 for bug fixes",
    is_complete=True
)
```

## Storage Structure

### InMemStore

Manages in-memory storage of tasks using a Python list. Provides low-level CRUD operations and ID generation.

**Internal State**:

| Attribute | Type | Description |
|-----------|------|-------------|
| `_tasks` | `list[Task]` | Private list storing all tasks |
| `_next_id` | `int` | Counter for generating unique IDs (starts at 1) |

**Operations**:

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `add` | `task: Task` | `Task` | Add a new task to storage |
| `get_all` | - | `list[Task]` | Retrieve all tasks |
| `get_by_id` | `task_id: int` | `Task \| None` | Find task by ID |
| `update` | `task_id: int, **updates` | `Task \| None` | Update task fields |
| `delete` | `task_id: int` | `bool` | Remove task from storage |
| `generate_id` | - | `int` | Generate next unique ID |

**Python Implementation**:
```python
from typing import Optional
from copy import deepcopy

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
        """Add a new task to storage."""
        self._tasks.append(task)
        return deepcopy(task)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks (returns copies)."""
        return [deepcopy(task) for task in self._tasks]

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Find task by ID (returns copy or None)."""
        for task in self._tasks:
            if task.id == task_id:
                return deepcopy(task)
        return None

    def update(self, task_id: int, **updates) -> Optional[Task]:
        """Update task fields by ID."""
        for task in self._tasks:
            if task.id == task_id:
                for key, value in updates.items():
                    if hasattr(task, key):
                        setattr(task, key, value)
                return deepcopy(task)
        return None

    def delete(self, task_id: int) -> bool:
        """Remove task from storage."""
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                return True
        return False

    def generate_id(self) -> int:
        """Generate next unique ID."""
        current_id = self._next_id
        self._next_id += 1
        return current_id
```

**Storage Characteristics**:
- **Persistence**: None - data resets when application closes
- **Capacity**: Limited by available memory (target: 1000 tasks)
- **Performance**: O(n) for search operations, O(1) for append
- **Concurrency**: Single-threaded (no locking required)
- **Data Integrity**: Returns copies to prevent external mutation

## Data Flow

### Create Task Flow
```
User Input (title, description)
    ↓
TodoManager.create_task()
    ↓
InMemStore.generate_id() → new_id
    ↓
Task(id=new_id, title, description, is_complete=False)
    ↓
InMemStore.add(task)
    ↓
Return Task to user
```

### Read Tasks Flow
```
User Request
    ↓
TodoManager.get_all_tasks()
    ↓
InMemStore.get_all()
    ↓
Return list[Task] (copies)
    ↓
CLI formats and displays
```

### Update Task Flow
```
User Input (task_id, new_title, new_description)
    ↓
TodoManager.update_task(task_id, title, description)
    ↓
InMemStore.get_by_id(task_id) → validate exists
    ↓
InMemStore.update(task_id, title=new_title, description=new_description)
    ↓
Return updated Task
```

### Delete Task Flow
```
User Input (task_id)
    ↓
TodoManager.delete_task(task_id)
    ↓
InMemStore.delete(task_id) → bool
    ↓
Return success/failure
```

## Validation Rules

### Task Creation
- ✅ Title is required (non-empty after stripping whitespace)
- ✅ Title length ≤ 500 characters
- ✅ Description is optional (defaults to empty string)
- ✅ Description length ≤ 500 characters
- ✅ is_complete defaults to False
- ✅ ID is auto-generated (user cannot specify)

### Task Update
- ✅ Task ID must exist in storage
- ✅ Title cannot be updated to empty string
- ✅ Title length ≤ 500 characters
- ✅ Description length ≤ 500 characters
- ✅ ID cannot be changed
- ✅ is_complete can be toggled

### Task Deletion
- ✅ Task ID must exist in storage
- ✅ Deleted IDs are never reused

## Error Handling

### Validation Errors
- **Empty Title**: `ValueError("Title cannot be empty")`
- **Title Too Long**: `ValueError("Title cannot exceed 500 characters")`
- **Description Too Long**: `ValueError("Description cannot exceed 500 characters")`

### Not Found Errors
- **Invalid Task ID**: Return `None` from storage operations
- **TodoManager** translates `None` to user-friendly error message

## Future Evolution

### Phase II: Database Migration

The current data model is designed to easily migrate to a database:

```python
# SQLAlchemy model (future)
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class TaskModel(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(500), nullable=False)
    description = Column(String(500), default="")
    is_complete = Column(Boolean, default=False)
```

**Migration Strategy**:
1. Keep Task dataclass for business logic
2. Add TaskModel for database ORM
3. Create mapper between Task ↔ TaskModel
4. Replace InMemStore with DatabaseStore
5. TodoManager interface remains unchanged

### Phase III: Additional Fields

Potential future enhancements:
- `created_at: datetime` - Timestamp when task was created
- `updated_at: datetime` - Timestamp of last modification
- `due_date: datetime | None` - Optional deadline
- `priority: int` - Priority level (1-5)
- `tags: list[str]` - Categorization tags
- `user_id: int` - For multi-user support

## Summary

The data model consists of:
1. **Task Entity**: Simple dataclass with id, title, description, is_complete
2. **InMemStore**: List-based storage with CRUD operations
3. **Validation**: Title required, length limits enforced
4. **ID Strategy**: Auto-increment starting from 1, never reused
5. **Evolution Path**: Designed for easy database migration

**Status**: ✅ Data model complete and ready for implementation
