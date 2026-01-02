# CLI Todo Application

A command-line todo application that helps a single user manage daily tasks during one session. Tasks exist only in memory and are discarded when the application exits.

## Features

- Add tasks with title and optional description
- View all tasks with their completion status
- Update task details
- Delete tasks by ID
- Mark tasks as complete or incomplete
- All data is stored in-memory only (no persistence)

## Requirements

- Python 3.13+
- UV package manager

## Installation

1. Clone the repository
2. Install dependencies with UV:
   ```bash
   uv sync
   ```

## Usage

### Add a Task

```bash
uv run todo add "Task title"
uv run todo add "Task title" -d "Task description"
```

### List All Tasks

```bash
uv run todo list
```

### Mark Task as Complete

```bash
uv run todo complete 1
```

### Mark Task as Incomplete

```bash
uv run todo incomplete 1
```

### Update Task

```bash
uv run todo update 1 --title "New title"
uv run todo update 1 --description "New description"
uv run todo update 1 --title "New title" --description "New description"
```

### Delete Task

```bash
uv run todo delete 1
```

### Get Help

```bash
uv run todo --help
uv run todo add --help
uv run todo list --help
uv run todo complete --help
uv run todo incomplete --help
uv run todo update --help
uv run todo delete --help
```

## Examples

```bash
# Add a task
uv run todo add "Buy groceries" -d "Milk, bread, eggs"

# Add a task without description
uv run todo add "Walk the dog"

# List all tasks
uv run todo list

# Mark task 1 as complete
uv run todo complete 1

# Update task 2
uv run todo update 2 --title "Updated title" --description "Updated description"

# Delete task 3
uv run todo delete 3
```

## Validation Rules

- Task titles: 1-200 characters, no control characters
- Task descriptions: 0-1000 characters, no control characters
- Task IDs: positive integers only
- Task status: either "pending" or "completed"

## Exit Codes

- `0`: Success
- `1`: Validation error or other error
- `2`: Resource not found (task not found)

## Note

All tasks exist only in memory and are discarded when the application exits. This is a single-user session-based application.