# CLI API Contract: Todo Application

**Feature**: CLI Todo Application
**Date**: 2026-01-01
**Branch**: 001-cli-todo-app

## Command Interface Specification

### Command Structure
```
uv run todo <command> [arguments] [options]
```

### Commands

#### 1. Add Task
- **Command**: `uv run todo add <title> [options]`
- **Arguments**:
  - `title` (required): Task title (string, 1-200 chars)
- **Options**:
  - `-d, --description`: Task description (string, 0-1000 chars)
- **Output**: Success message with assigned task ID
- **Exit Code**: 0 on success, non-zero on error
- **Example**: `uv run todo add "Buy groceries" -d "Milk, bread, eggs"`

#### 2. List Tasks
- **Command**: `uv run todo list`
- **Arguments**: None
- **Options**: None
- **Output**: Formatted table of all tasks with ID, status, title, and description
- **Exit Code**: 0 on success, non-zero on error
- **Example**: `uv run todo list`

#### 3. Complete Task
- **Command**: `uv run todo complete <id>`
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Options**: None
- **Output**: Success message confirming status change
- **Exit Code**: 0 on success, non-zero on error
- **Example**: `uv run todo complete 1`

#### 4. Incomplete Task
- **Command**: `uv run todo incomplete <id>`
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Options**: None
- **Output**: Success message confirming status change
- **Exit Code**: 0 on success, non-zero on error
- **Example**: `uv run todo incomplete 1`

#### 5. Update Task
- **Command**: `uv run todo update <id> [options]`
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Options**:
  - `--title`: New task title (string, 1-200 chars)
  - `--description`: New task description (string, 0-1000 chars)
- **Output**: Success message confirming update
- **Exit Code**: 0 on success, non-zero on error
- **Example**: `uv run todo update 1 --title "Updated title" --description "Updated description"`

#### 6. Delete Task
- **Command**: `uv run todo delete <id>`
- **Arguments**:
  - `id` (required): Task ID (positive integer)
- **Options**: None
- **Output**: Success message confirming deletion
- **Exit Code**: 0 on success, non-zero on error
- **Example**: `uv run todo delete 1`

#### 7. Help
- **Command**: `uv run todo --help` or `uv run todo -h`
- **Arguments**: None
- **Options**: None
- **Output**: Help text explaining all available commands
- **Exit Code**: 0
- **Example**: `uv run todo --help`

## Data Models

### Task
```json
{
  "id": 1,
  "title": "string (1-200 chars)",
  "description": "string (0-1000 chars, optional)",
  "status": "pending|completed",
  "created_at": "ISO 8601 datetime string"
}
```

## Error Handling

### Standard Error Format
- **Output**: Error message to stderr
- **Exit Code**: Non-zero value indicating error type

### Error Types
- **Invalid Input**: Task title empty, invalid ID format, etc. (Exit code: 1)
- **Not Found**: Task with given ID doesn't exist (Exit code: 2)
- **Validation Error**: Input validation failed (Exit code: 3)
- **General Error**: Unexpected error occurred (Exit code: 4)

## Success Output Format
- **Output**: Success messages to stdout
- **Exit Code**: 0

## Exit Codes
- `0`: Success
- `1`: Invalid input
- `2`: Resource not found
- `3`: Validation error
- `4`: General error

## Environment Requirements

- **Python Version**: 3.13+ (managed by UV)
- **Dependency Manager**: UV (mandatory for all operations)
- **Execution**: All commands must be run via `uv run` to ensure proper environment isolation