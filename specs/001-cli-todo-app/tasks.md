# Development Tasks: CLI Todo Application

**Feature**: CLI Todo Application
**Branch**: 001-cli-todo-app
**Generated**: 2026-01-01
**Dependencies**: plan.md, spec.md, data-model.md, contracts/cli-api-contract.md

## Phase 1: Project Setup

**Goal**: Initialize project structure and environment with UV as mandatory dependency manager.

**Independent Test**: Project can be set up with `uv sync` and basic Python package structure is in place.

- [x] T001 Create project root directory structure with src/, tests/, and docs/
- [x] T002 Create pyproject.toml with Python 3.13+ requirement and basic metadata
- [x] T003 Set up UV virtual environment and generate uv.lock file
- [x] T004 Create src/todo_app/__init__.py and package structure per plan
- [x] T005 Create src/todo_app/models/, src/todo_app/services/, src/todo_app/cli/, src/todo_app/utils/ directories
- [x] T006 Create tests/unit/, tests/integration/, and tests/conftest.py directories
- [x] T007 Add basic configuration files (.gitignore, .python-version)

## Phase 2: Foundational Components

**Goal**: Implement core data models and validation utilities that all user stories depend on.

**Independent Test**: Core models can be imported and basic validation functions work correctly.

- [x] T008 [P] Create Task model in src/todo_app/models/task.py with all required attributes
- [x] T009 [P] Create TaskList model in src/todo_app/models/task_list.py with in-memory storage
- [x] T010 [P] Create validators module in src/todo_app/utils/validators.py with validation functions
- [x] T011 [P] Create custom exception classes in src/todo_app/utils/exceptions.py
- [x] T012 [P] Create basic test files for models in tests/unit/models/
- [x] T013 [P] Create basic test files for utilities in tests/unit/utils/

## Phase 3: User Story 1 - Add New Tasks (P1)

**Goal**: Implement functionality to add new tasks with title and optional description.

**Independent Test**: Can run `uv run todo add "Test task"` and verify the task appears in the system.

**User Story**: A user wants to quickly add a new task to their todo list from the command line. They run the todo application with an "add" command and provide a task title, with an optional description. The system adds the task to the in-memory list and displays a confirmation.

**Acceptance Scenarios**:
1. Given the application is running, When user runs "todo add 'Buy groceries'", Then a new task with title "Buy groceries" is added to the list with a unique ID and status of incomplete
2. Given the application is running, When user runs "todo add 'Buy groceries' -d 'Milk, bread, eggs'", Then a new task with title "Buy groceries" and description "Milk, bread, eggs" is added to the list with a unique ID and status of incomplete

- [x] T014 [P] [US1] Create TaskService in src/todo_app/services/task_service.py with add_task method
- [x] T015 [P] [US1] Implement add_task logic with ID assignment and validation
- [x] T016 [US1] Create CLI argument parser in src/todo_app/cli/main.py for add command
- [x] T017 [US1] Implement add command handler in CLI that calls TaskService
- [x] T018 [P] [US1] Write unit tests for TaskService.add_task functionality
- [x] T019 [P] [US1] Write unit tests for Task model creation and validation
- [x] T020 [US1] Write integration tests for add command in tests/integration/cli/
- [x] T021 [US1] Test acceptance scenario 1: add task with title only
- [x] T022 [US1] Test acceptance scenario 2: add task with title and description

## Phase 4: User Story 2 - View All Tasks (P1)

**Goal**: Implement functionality to display all tasks with their completion status.

**Independent Test**: Can run `uv run todo list` and see all tasks formatted with ID, status, title, and description.

**User Story**: A user wants to see all their tasks with their current status (complete/incomplete) to understand what needs to be done. They run the todo application with a "list" command and see a formatted list of all tasks.

**Acceptance Scenarios**:
1. Given the application has tasks in the list, When user runs "todo list", Then all tasks are displayed with their ID, title, completion status, and description if present
2. Given the application has no tasks in the list, When user runs "todo list", Then a message indicates there are no tasks to display

- [x] T023 [P] [US2] Implement list_tasks method in TaskService in src/todo_app/services/task_service.py
- [x] T024 [US2] Create CLI handler for list command in src/todo_app/cli/main.py
- [x] T025 [US2] Implement task formatting and display logic in CLI
- [x] T026 [P] [US2] Write unit tests for list_tasks functionality
- [x] T027 [US2] Write integration tests for list command in tests/integration/cli/
- [x] T028 [US2] Test acceptance scenario 1: list tasks with data
- [x] T029 [US2] Test acceptance scenario 2: list tasks when empty

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (P2)

**Goal**: Implement functionality to update task completion status.

**Independent Test**: Can run `uv run todo complete 1` and `uv run todo incomplete 1` to change task status.

**User Story**: A user wants to update the status of a task after completing it or marking it as incomplete again. They run the todo application with a "complete" or "incomplete" command and provide a task ID.

**Acceptance Scenarios**:
1. Given a task exists in the list with incomplete status, When user runs "todo complete 1", Then the task status changes to complete and is reflected when viewing the list
2. Given a task exists in the list with complete status, When user runs "todo incomplete 1", Then the task status changes to incomplete and is reflected when viewing the list

- [x] T030 [P] [US3] Add complete_task and incomplete_task methods to TaskService
- [x] T031 [US3] Create CLI handlers for complete and incomplete commands
- [x] T032 [P] [US3] Write unit tests for status update functionality
- [x] T033 [US3] Write integration tests for complete/incomplete commands
- [x] T034 [US3] Test acceptance scenario 1: mark incomplete task as complete
- [x] T035 [US3] Test acceptance scenario 2: mark complete task as incomplete

## Phase 6: User Story 4 - Update Task Details (P2)

**Goal**: Implement functionality to modify task title and description.

**Independent Test**: Can run `uv run todo update 1 --title "New title"` and `uv run todo update 1 --description "New description"` to change task details.

**User Story**: A user wants to modify the title or description of an existing task. They run the todo application with an "update" command and provide the task ID along with the new details.

**Acceptance Scenarios**:
1. Given a task exists in the list, When user runs "todo update 1 --title 'Updated title'", Then the task title is updated while other details remain unchanged
2. Given a task exists in the list, When user runs "todo update 1 --description 'Updated description'", Then the task description is updated while other details remain unchanged

- [x] T036 [P] [US4] Add update_task method to TaskService with title/description update logic
- [x] T037 [US4] Create CLI handler for update command with title/description options
- [x] T038 [P] [US4] Write unit tests for update_task functionality
- [x] T039 [US4] Write integration tests for update command
- [x] T040 [US4] Test acceptance scenario 1: update task title
- [x] T041 [US4] Test acceptance scenario 2: update task description

## Phase 7: User Story 5 - Delete Tasks (P2)

**Goal**: Implement functionality to remove tasks by ID.

**Independent Test**: Can run `uv run todo delete 1` to remove a task from the system.

**User Story**: A user wants to remove a task from their list when it's no longer needed. They run the todo application with a "delete" command and provide the task ID.

**Acceptance Scenarios**:
1. Given a task exists in the list, When user runs "todo delete 1", Then the task is removed from the list and no longer appears when viewing tasks
2. Given a non-existent task ID is provided, When user runs "todo delete 999", Then an appropriate error message is displayed

- [x] T042 [P] [US5] Add delete_task method to TaskService with removal logic
- [x] T043 [US5] Create CLI handler for delete command
- [x] T044 [P] [US5] Write unit tests for delete_task functionality
- [x] T045 [US5] Write integration tests for delete command
- [x] T046 [US5] Test acceptance scenario 1: delete existing task
- [x] T047 [US5] Test acceptance scenario 2: delete non-existent task with error handling

## Phase 8: Error Handling and Validation

**Goal**: Implement comprehensive error handling and input validation across all commands.

**Independent Test**: All invalid inputs produce appropriate error messages with correct exit codes.

- [x] T048 [P] Enhance validators.py with comprehensive input validation
- [x] T049 [P] Implement proper error handling in CLI layer with exit codes
- [x] T050 [P] Add validation tests for edge cases in tests/unit/
- [x] T051 [P] Test error scenarios for all commands in integration tests
- [x] T052 Add validation for task title length (1-200 chars)
- [x] T053 Add validation for task description length (0-1000 chars)
- [x] T054 Add validation for valid task IDs and error handling

## Phase 9: Help and Documentation

**Goal**: Implement help system and ensure all commands are properly documented.

**Independent Test**: Can run `uv run todo --help` and see comprehensive help information.

- [x] T055 [P] Implement help text for all commands in CLI argument parser
- [x] T056 Add comprehensive help messages for each command and option
- [x] T057 Test help functionality for all commands
- [x] T058 Update README with usage instructions

## Phase 10: Interactive Mode Implementation

**Goal**: Implement persistent interactive shell mode that keeps tasks in memory until user explicitly exits.

**Independent Test**: Can run `uv run todo --interactive` and add/list/update tasks that persist during the session.

- [x] T067 [P] Add interactive mode functionality to CLI with persistent task storage
- [x] T068 [P] Implement command parser for interactive shell (add, list, complete, incomplete, update, delete, help, exit)
- [x] T069 [P] Add session persistence - tasks remain in memory during interactive session
- [x] T070 [P] Implement proper cleanup when user explicitly exits interactive mode
- [x] T071 [P] Add help command for interactive mode
- [x] T072 [P] Write unit tests for interactive mode functionality
- [x] T073 [P] Write integration tests for interactive mode
- [x] T074 [P] Test that tasks persist during session and are cleared on exit

## Phase 11: Polish & Cross-Cutting Concerns

**Goal**: Complete the application with proper exit handling, performance, and user experience.

**Independent Test**: Application follows all constitution principles and provides good user experience.

- [x] T059 [P] Implement proper cleanup on application exit (clear in-memory tasks)
- [x] T060 [P] Add performance validation to ensure <100ms response times
- [x] T061 [P] Create comprehensive test suite covering all functionality
- [x] T062 [P] Add logging capabilities for debugging
- [x] T063 [P] Optimize imports and code structure for performance
- [x] T064 [P] Run full test suite to ensure all functionality works together
- [x] T065 [P] Verify all constitution compliance requirements are met
- [x] T066 [P] Final integration testing of complete workflow

## Dependencies

- **User Story 1 (Add)**: Depends on Phase 1 (Setup) and Phase 2 (Foundational)
- **User Story 2 (List)**: Depends on Phase 1 (Setup), Phase 2 (Foundational), and US1 (Task creation)
- **User Story 3 (Complete/Incomplete)**: Depends on previous phases
- **User Story 4 (Update)**: Depends on previous phases
- **User Story 5 (Delete)**: Depends on previous phases
- **Phase 8-10**: Can run in parallel after all user stories are implemented

## Parallel Execution Examples

**Per User Story**:
- US1: T014-T015 (service logic) can run in parallel with T016-T017 (CLI logic)
- US2: T023 (service logic) can run in parallel with T024-T025 (CLI logic)
- US3: T030 (service logic) can run in parallel with T031 (CLI logic)
- US4: T036 (service logic) can run in parallel with T037 (CLI logic)
- US5: T042 (service logic) can run in parallel with T043 (CLI logic)

**Across User Stories**:
- All unit tests (T018, T026, T032, T038, T044) can be developed in parallel
- All integration tests (T020, T027, T033, T039, T045) can be developed in parallel after service logic is complete

## Implementation Strategy

**MVP Scope**: Phases 1-3 (Setup, Foundation, and User Story 1) - Basic add functionality
**Incremental Delivery**: Each user story phase delivers independently testable functionality
**Risk Mitigation**: Core models and validation in Phase 2 addresses architectural risks early