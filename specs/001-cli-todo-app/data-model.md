# Data Model: CLI Todo Application

**Feature**: CLI Todo Application
**Date**: 2026-01-01
**Branch**: 001-cli-todo-app

## Task Entity

### Attributes

| Field | Type | Required | Validation | Description |
|-------|------|----------|------------|-------------|
| id | int | Yes | Positive integer | Sequential unique identifier assigned on creation |
| title | str | Yes | 1-200 characters, non-empty | Task title/description in short form |
| description | str | No | 0-1000 characters | Detailed task description (optional) |
| status | str | Yes | Enum: "pending", "completed" | Current completion status of the task |
| created_at | datetime | Yes | ISO 8601 format | Timestamp when task was created |

### State Transitions

- **Initial State**: `status = "pending"` (default for new tasks)
- **Transitions**:
  - `"pending"` → `"completed"` (when task is marked complete)
  - `"completed"` → `"pending"` (when task is marked incomplete)

### Validation Rules

1. **Title Validation**:
   - Must be 1-200 characters long
   - Cannot be empty or contain only whitespace
   - Should not contain control characters

2. **Description Validation**:
   - Must be 0-1000 characters long (empty allowed)
   - Should not contain control characters

3. **ID Validation**:
   - Must be positive integer
   - Must be unique within the application session
   - Auto-generated sequentially starting from 1

4. **Status Validation**:
   - Only allowed values: "pending", "completed"
   - Case-sensitive
   - Required field

## Task List (Collection)

### Attributes

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| tasks | List[Task] | Yes | Collection of Task objects in memory |
| next_id | int | Yes | Counter for next available task ID |

### Operations

1. **Add Task**: Add a new Task object to the collection
2. **Get Task**: Retrieve a Task by ID
3. **Update Task**: Modify existing Task attributes
4. **Delete Task**: Remove Task from collection
5. **List Tasks**: Return all Tasks in collection
6. **Filter Tasks**: Return Tasks matching specific criteria (e.g., status)

### Constraints

1. **In-Memory Only**: All tasks exist only during application session
2. **Session Bound**: Tasks are cleared when application exits
3. **Unique IDs**: Each task must have a unique ID within the session
4. **Sequential IDs**: IDs assigned sequentially starting from 1

## Relationships

- **Task List** contains 0 to N **Task** entities
- Each **Task** belongs to exactly one **Task List** (the current session)

## Data Flow

```
User Input → Validation → Task Creation → Task List Storage → Persistence in Memory
```

The data model follows the requirements from the feature specification:
- FR-001: Tasks have title and optional description
- FR-002: Each task has a unique ID
- FR-003: Tasks have completion status
- FR-007: Data stored in memory only
- FR-008: Data cleared on application exit