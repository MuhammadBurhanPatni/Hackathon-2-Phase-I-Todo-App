"""
Custom exception classes for the todo application.
Provides specific exception types for different error scenarios.
"""


class TaskError(Exception):
    """Base exception class for task-related errors."""
    pass


class TaskNotFoundError(TaskError):
    """Raised when a task with the given ID is not found."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task with ID {task_id} not found")


class InvalidTaskDataError(TaskError):
    """Raised when task data is invalid according to validation rules."""
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class InvalidTaskIdError(TaskError):
    """Raised when a task ID is invalid."""
    def __init__(self, task_id, message: str = "Invalid task ID"):
        self.task_id = task_id
        self.message = message
        super().__init__(f"{message}: {task_id}")