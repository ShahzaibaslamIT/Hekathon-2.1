---
description: "Task list for In-Memory Todo List implementation"
---

# Tasks: In-Memory Todo List

**Input**: Design documents from `/specs/001-todo-crud/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, research.md

**Tests**: No test tasks included - tests not explicitly requested in specification

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below use single project structure per plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Verify Python 3.13+ installation and uv package manager
- [X] T002 Verify project directory structure exists (src/, tests/, specs/)
- [X] T003 Verify CLAUDE.md and constitution.md are in place

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Create Task dataclass in src/models/task.py with id, title, description, is_complete attributes
- [X] T005 [P] Create InMemStore class in src/services/storage.py with list-based storage and ID generation
- [X] T006 Create TodoManager class in src/services/todo_manager.py with basic structure and InMemStore integration

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new tasks and view all existing tasks

**Independent Test**: Add several tasks with titles and descriptions, then view the complete list. Verify tasks display with IDs, titles, and completion status.

### Implementation for User Story 1

- [X] T007 [P] [US1] Implement create_task method in src/services/todo_manager.py (title validation, ID generation, add to storage)
- [X] T008 [P] [US1] Implement get_all_tasks method in src/services/todo_manager.py (retrieve all tasks from storage)
- [X] T009 [US1] Create menu display function in src/cli/menu.py (show 6 options: Add, View, Edit, Complete, Delete, Exit)
- [X] T010 [US1] Implement add_task_command in src/cli/commands.py (prompt for title/description, call TodoManager.create_task)
- [X] T011 [US1] Implement view_tasks_command in src/cli/commands.py (call TodoManager.get_all_tasks, format output with [x]/[ ] status)
- [X] T012 [US1] Create main application loop in src/main.py (initialize TodoManager, display menu, handle user input, route to commands)
- [X] T013 [US1] Add error handling for empty title in src/cli/commands.py add_task_command
- [X] T014 [US1] Add empty list message in src/cli/commands.py view_tasks_command ("No tasks found")

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add and view tasks.

---

## Phase 4: User Story 2 - Mark Tasks Complete or Incomplete (Priority: P2)

**Goal**: Enable users to toggle task completion status

**Independent Test**: Create tasks, mark them complete (verify [x] display), mark them incomplete (verify [ ] display), attempt to toggle non-existent task ID (verify error message).

### Implementation for User Story 2

- [X] T015 [P] [US2] Implement toggle_complete method in src/services/todo_manager.py (find task by ID, toggle is_complete field)
- [X] T016 [P] [US2] Implement get_task_by_id method in src/services/todo_manager.py (retrieve single task from storage)
- [X] T017 [US2] Implement toggle_complete_command in src/cli/commands.py (prompt for ID, call TodoManager.toggle_complete, display result)
- [X] T018 [US2] Add error handling for invalid task ID in src/cli/commands.py toggle_complete_command
- [X] T019 [US2] Update menu routing in src/main.py to handle option 4 (Mark Complete/Incomplete)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can add, view, and toggle completion status.

---

## Phase 5: User Story 3 - Edit Task Details (Priority: P3)

**Goal**: Enable users to modify task title and description

**Independent Test**: Create a task, edit its title only (verify description unchanged), edit description only (verify title unchanged), edit both fields, attempt to edit non-existent task ID (verify error message).

### Implementation for User Story 3

- [X] T020 [P] [US3] Implement update_task method in src/services/todo_manager.py (find task by ID, update title and/or description)
- [X] T021 [US3] Implement edit_task_command in src/cli/commands.py (prompt for ID, show current values, prompt for new values, call TodoManager.update_task)
- [X] T022 [US3] Add logic to keep current value if user presses Enter without input in src/cli/commands.py edit_task_command
- [X] T023 [US3] Add error handling for invalid task ID in src/cli/commands.py edit_task_command
- [X] T024 [US3] Add error handling for empty title in src/cli/commands.py edit_task_command
- [X] T025 [US3] Update menu routing in src/main.py to handle option 3 (Edit Task)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can add, view, toggle, and edit tasks.

---

## Phase 6: User Story 4 - Remove Tasks (Priority: P4)

**Goal**: Enable users to permanently delete tasks

**Independent Test**: Create multiple tasks, delete one by ID (verify removed from list), attempt to delete non-existent task ID (verify error message), verify other tasks remain unchanged.

### Implementation for User Story 4

- [X] T026 [P] [US4] Implement delete_task method in src/services/todo_manager.py (find task by ID, remove from storage)
- [X] T027 [US4] Implement delete_task_command in src/cli/commands.py (prompt for ID, show task details, confirm deletion, call TodoManager.delete_task)
- [X] T028 [US4] Add confirmation prompt in src/cli/commands.py delete_task_command (require "yes" to confirm)
- [X] T029 [US4] Add error handling for invalid task ID in src/cli/commands.py delete_task_command
- [X] T030 [US4] Update menu routing in src/main.py to handle option 5 (Delete Task)

**Checkpoint**: All user stories should now be independently functional. Full CRUD operations available.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T031 [P] Add type hints to all functions in src/models/task.py
- [X] T032 [P] Add type hints to all functions in src/services/storage.py
- [X] T033 [P] Add type hints to all functions in src/services/todo_manager.py
- [X] T034 [P] Add type hints to all functions in src/cli/menu.py
- [X] T035 [P] Add type hints to all functions in src/cli/commands.py
- [X] T036 [P] Add type hints to all functions in src/main.py
- [X] T037 [P] Add docstrings to all public methods in src/models/task.py
- [X] T038 [P] Add docstrings to all public methods in src/services/storage.py
- [X] T039 [P] Add docstrings to all public methods in src/services/todo_manager.py
- [X] T040 Add input validation for non-numeric ID input across all commands in src/cli/commands.py
- [X] T041 Add graceful exit handling in src/main.py (option 6, display goodbye message)
- [X] T042 Run ruff format on all source files to ensure consistent code style
- [X] T043 Run ruff check on all source files and fix any linting issues
- [X] T044 Verify application runs successfully with uv run src/main.py
- [X] T045 Test complete workflow: add 3 tasks, mark 1 complete, edit 1, delete 1, view all, exit

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Requires get_task_by_id but is independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Requires get_task_by_id but is independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Models before services (T004 before T006)
- Services before CLI commands (T006 before T007-T008)
- Commands before menu routing (T010-T011 before T012)
- Core implementation before error handling
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks can run sequentially (verification tasks)
- Foundational tasks T004 and T005 can run in parallel (different files)
- Within User Story 1: T007 and T008 can run in parallel (different methods)
- Within User Story 1: T010 and T011 can run in parallel (different commands)
- Within User Story 2: T015 and T016 can run in parallel (different methods)
- Within User Story 3: T020 can run independently
- Within User Story 4: T026 can run independently
- All Polish tasks T031-T039 can run in parallel (different files)
- Different user stories can be worked on in parallel by different team members after Foundational phase

---

## Parallel Example: User Story 1

```bash
# Launch foundational tasks together:
Task: "Create Task dataclass in src/models/task.py"
Task: "Create InMemStore class in src/services/storage.py"

# Launch User Story 1 service methods together:
Task: "Implement create_task method in src/services/todo_manager.py"
Task: "Implement get_all_tasks method in src/services/todo_manager.py"

# Launch User Story 1 CLI commands together:
Task: "Implement add_task_command in src/cli/commands.py"
Task: "Implement view_tasks_command in src/cli/commands.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T003)
2. Complete Phase 2: Foundational (T004-T006) - CRITICAL - blocks all stories
3. Complete Phase 3: User Story 1 (T007-T014)
4. **STOP and VALIDATE**: Test User Story 1 independently
   - Run: `uv run src/main.py`
   - Add multiple tasks
   - View task list
   - Verify IDs, titles, descriptions, status display
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (T007-T014) → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 (T015-T019) → Test independently → Deploy/Demo
4. Add User Story 3 (T020-T025) → Test independently → Deploy/Demo
5. Add User Story 4 (T026-T030) → Test independently → Deploy/Demo
6. Add Polish (T031-T045) → Final validation → Deploy
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T006)
2. Once Foundational is done:
   - Developer A: User Story 1 (T007-T014)
   - Developer B: User Story 2 (T015-T019)
   - Developer C: User Story 3 (T020-T025)
   - Developer D: User Story 4 (T026-T030)
3. Stories complete and integrate independently
4. Team completes Polish together (T031-T045)

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No tests included - not requested in specification
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All code generated by Claude Code per SDD constitutional principle

---

## Task Summary

**Total Tasks**: 45
- Setup: 3 tasks
- Foundational: 3 tasks
- User Story 1 (P1 - MVP): 8 tasks
- User Story 2 (P2): 5 tasks
- User Story 3 (P3): 6 tasks
- User Story 4 (P4): 5 tasks
- Polish: 15 tasks

**Parallel Opportunities**: 15 tasks marked with [P] can run concurrently

**MVP Scope**: Phases 1-3 (T001-T014) = 14 tasks for minimum viable product

**Independent Test Criteria**:
- US1: Add and view tasks
- US2: Toggle completion status
- US3: Edit task details
- US4: Delete tasks
