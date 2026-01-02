# Quickstart Guide: CLI Todo Application

**Feature**: CLI Todo Application
**Date**: 2026-01-01
**Branch**: 001-cli-todo-app

## Setup

### Prerequisites
- Python 3.13+
- UV package manager (mandatory)

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd <repository-name>

# Install dependencies using UV (mandatory tool)
uv sync

# Or install in development mode
uv develop

# Run the application
uv run todo --help
```

### Development Setup
```bash
# Create virtual environment with UV
uv venv

# Activate virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv sync

# Run tests
uv run pytest

# Run the application directly
uv run todo list
```

## Usage

### Basic Commands

#### Add a new task
```bash
# Add a task with title only
uv run todo add "Buy groceries"

# Add a task with title and description
uv run todo add "Buy groceries" -d "Milk, bread, eggs"
```

#### List all tasks
```bash
# View all tasks with status
uv run todo list
```

#### Mark task as complete
```bash
# Mark task with ID 1 as complete
uv run todo complete 1
```

#### Mark task as incomplete
```bash
# Mark task with ID 1 as incomplete
uv run todo incomplete 1
```

#### Update task details
```bash
# Update task title
uv run todo update 1 --title "Updated title"

# Update task description
uv run todo update 1 --description "Updated description"

# Update both title and description
uv run todo update 1 --title "New title" --description "New description"
```

#### Delete a task
```bash
# Delete task with ID 1
uv run todo delete 1
```

#### Get help
```bash
# Show help information
uv run todo --help
```

## Example Workflow

```bash
# Add some tasks
uv run todo add "Complete project proposal" -d "Finish the initial draft and send for review"
uv run todo add "Buy groceries"
uv run todo add "Schedule team meeting"

# View all tasks
uv run todo list

# Mark a task as complete
uv run todo complete 1

# Update a task description
uv run todo update 2 --description "Milk, bread, eggs, fruits, vegetables"

# Delete a task that's no longer needed
uv run todo delete 3

# View updated list
uv run todo list
```

## Expected Output Format

### List command output:
```
ID  | Status    | Title                    | Description
----|-----------|--------------------------|------------------
1   | completed | Complete project proposal| Finish the initial...
2   | pending   | Buy groceries           | Milk, bread, eggs...
```

### Success messages:
- "Task added successfully with ID: X"
- "Task X marked as complete"
- "Task X marked as incomplete"
- "Task X updated successfully"
- "Task X deleted successfully"

### Error messages:
- "Error: Task with ID X not found"
- "Error: Invalid task ID"
- "Error: Task title cannot be empty"

## UV Commands Reference

- `uv sync`: Install all dependencies from pyproject.toml
- `uv run <command>`: Run a command in the project environment
- `uv lock`: Update the lock file with current dependencies
- `uv venv`: Create a new virtual environment
- `uv pip install <package>`: Install additional packages