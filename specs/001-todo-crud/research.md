# Research: In-Memory Todo List

**Feature**: 001-todo-crud
**Date**: 2026-01-06
**Purpose**: Document technical decisions and rationale for implementation approach

## Overview

This document captures the research and decision-making process for implementing an in-memory todo list CLI application in Python 3.13. All decisions align with Phase I constitutional requirements and user specifications.

## Technical Decisions

### 1. Programming Language: Python 3.13+

**Decision**: Use Python 3.13 or higher

**Rationale**:
- Constitutional requirement (Principle V: Python & Tooling Standards)
- Modern Python features: improved type hints, dataclasses, pattern matching
- Excellent standard library support for CLI applications
- No external dependencies needed for core functionality
- Easy to evolve to web/API in future phases

**Alternatives Considered**:
- Python 3.11/3.12: Rejected - constitution mandates 3.13+
- Other languages: Not considered - constitution specifies Python

### 2. Data Storage: In-Memory Python List

**Decision**: Use Python list wrapped in InMemStore class

**Rationale**:
- Constitutional requirement (Principle III: Memory-First Persistence)
- Simple and performant for up to 1000 tasks
- No external dependencies or setup required
- Easy to replace with database in future phases
- Supports all CRUD operations efficiently

**Alternatives Considered**:
- Dictionary storage: Rejected - list provides natural ordering and simpler iteration
- SQLite in-memory: Rejected - violates "no database" Phase I constraint
- File-based storage: Rejected - violates Phase I requirements

**Implementation Approach**:
```python
class InMemStore:
    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id: int = 1
```

### 3. Data Model: Python Dataclass

**Decision**: Use `@dataclass` for Task model

**Rationale**:
- Built-in Python feature (no dependencies)
- Automatic `__init__`, `__repr__`, `__eq__` methods
- Type hints support for better IDE experience
- Immutable ID with mutable fields via `field(init=False)`
- Clean, readable code

**Alternatives Considered**:
- Plain class: Rejected - more boilerplate, less Pythonic
- NamedTuple: Rejected - immutability conflicts with edit requirements
- Pydantic: Rejected - external dependency, overkill for Phase I

**Implementation Approach**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    is_complete: bool = False
```

### 4. CLI Interface: Simple Menu Loop

**Decision**: Use `while True` loop with numeric menu selections

**Rationale**:
- User specification: "Simple while True loop with numeric menu selections"
- No learning curve - intuitive for all users
- Standard library `input()` function sufficient
- Easy to test and maintain
- Supports all required operations

**Alternatives Considered**:
- argparse CLI: Rejected - user wants interactive menu, not command-line args
- Click/Typer: Rejected - external dependencies, more complex than needed
- Rich TUI: Rejected - external dependency, overkill for Phase I

**Menu Structure**:
```
=== Todo List Menu ===
1. Add Task
2. View All Tasks
3. Edit Task
4. Mark Complete/Incomplete
5. Delete Task
6. Exit
```

### 5. Architecture Pattern: Layered Architecture

**Decision**: Three-layer architecture (Models, Services, CLI)

**Rationale**:
- Constitutional requirement (Principle II: Clean Code & Architecture)
- Clear separation of concerns
- Supports future evolution (Principle IV)
- Easy to test each layer independently
- Industry best practice for maintainable code

**Layers**:
1. **Models Layer** (`src/models/`): Data structures (Task dataclass)
2. **Services Layer** (`src/services/`): Business logic (TodoManager, InMemStore)
3. **CLI Layer** (`src/cli/`): User interface (menu, commands)

**Alternatives Considered**:
- Single file: Rejected - violates clean code principles, not maintainable
- MVC pattern: Rejected - overkill for CLI application
- Hexagonal architecture: Rejected - too complex for Phase I scope

### 6. ID Generation Strategy: Auto-Increment Integer

**Decision**: Sequential integer IDs starting from 1, never reused

**Rationale**:
- User specification: "Simple incrementing integer"
- Easy for users to reference tasks by ID
- No external dependencies (UUID would require import)
- Predictable and debuggable
- Sufficient for single-user, in-memory application

**Alternatives Considered**:
- UUID: Rejected - overkill, harder for users to type
- Hash-based: Rejected - unnecessary complexity
- Reuse deleted IDs: Rejected - could confuse users

**Implementation**:
```python
self._next_id = 1
# On create:
task_id = self._next_id
self._next_id += 1
```

### 7. Error Handling: Descriptive Messages

**Decision**: User-friendly error messages for all failure cases

**Rationale**:
- Specification requirement: "Clear error messages"
- Improves user experience
- Helps with debugging
- No stack traces shown to users

**Error Categories**:
- Invalid ID: "Error: Task with ID {id} not found"
- Empty title: "Error: Title cannot be empty"
- Invalid input: "Error: Please enter a valid number"
- Invalid menu choice: "Error: Invalid choice. Please select 1-6"

### 8. Testing Strategy: pytest with Unit and Integration Tests

**Decision**: Use pytest for all testing

**Rationale**:
- Constitutional requirement (Principle V: Python & Tooling Standards)
- Industry standard for Python testing
- Simple syntax, powerful features
- pytest-cov for coverage reporting
- Supports both unit and integration tests

**Test Structure**:
- Unit tests: Test individual components (Task, InMemStore, TodoManager)
- Integration tests: Test complete workflows (add → view → edit → delete)

### 9. Type Hints: Full Type Annotation

**Decision**: Add type hints to all functions and classes

**Rationale**:
- User specification: "Add Type Hints"
- Python 3.13 has excellent type hint support
- Improves IDE autocomplete and error detection
- Self-documenting code
- Catches bugs before runtime

**Example**:
```python
def create_task(self, title: str, description: str = "") -> Task:
    ...
```

### 10. Dependencies: Standard Library Only

**Decision**: No external dependencies for core functionality

**Rationale**:
- User specification: "Use standard library"
- Minimizes setup complexity
- Faster startup time
- No dependency management issues
- Aligns with simplicity goals

**Dev Dependencies Only**:
- pytest: Testing framework
- pytest-cov: Coverage reporting
- ruff: Linting and formatting (already configured)

## Performance Considerations

### Expected Performance

- **Task Creation**: O(1) - append to list
- **View All Tasks**: O(n) - iterate through list
- **Find by ID**: O(n) - linear search (acceptable for ≤1000 tasks)
- **Update Task**: O(n) - find + update
- **Delete Task**: O(n) - find + remove

### Optimization Opportunities (Future Phases)

- Use dictionary for O(1) ID lookup if performance becomes issue
- Add indexing for search/filter operations
- Implement pagination for large task lists

## Security Considerations

### Phase I Scope

- No authentication required (single-user, local)
- No network exposure (local CLI only)
- No sensitive data storage (tasks are ephemeral)
- Input validation for title/description length

### Future Phases

- Add user authentication when multi-user support added
- Sanitize inputs when web interface added
- Implement access controls for shared tasks

## Migration Path (Future Phases)

### Phase II: Persistent Storage

1. Replace InMemStore with DatabaseStore
2. Keep TodoManager interface unchanged
3. Add SQLAlchemy or similar ORM
4. Task dataclass maps directly to database model

### Phase III: Web Interface

1. Keep TodoManager as business logic layer
2. Add FastAPI/Flask web framework
3. CLI and web share same TodoManager
4. RESTful API endpoints mirror CLI operations

### Phase IV: Cloud Deployment

1. Containerize with Docker
2. Deploy to cloud platform (AWS/GCP/Azure)
3. Add cloud database (PostgreSQL/MySQL)
4. Implement authentication and multi-tenancy

## Conclusion

All technical decisions align with constitutional requirements and user specifications. The architecture is simple enough for Phase I while supporting future evolution. No external dependencies are required for core functionality, and all components use Python standard library features.

**Ready for Implementation**: ✅ All decisions documented and justified
