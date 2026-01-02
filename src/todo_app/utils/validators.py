"""
Input validation utilities for the todo application.
Validates task titles, descriptions, IDs, and other inputs according to requirements.
"""


def validate_task_title(title: str) -> tuple[bool, str]:
    """
    Validate task title according to requirements.

    Args:
        title: Task title to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not title:
        return False, "Task title cannot be empty"

    if not title.strip():
        return False, "Task title cannot be empty after trimming whitespace"

    if len(title) < 1 or len(title) > 200:
        return False, "Task title must be between 1 and 200 characters"

    if any(ord(c) < 32 and c != '\t' and c != '\n' for c in title):
        return False, "Task title cannot contain control characters"

    return True, ""


def validate_task_description(description: str) -> tuple[bool, str]:
    """
    Validate task description according to requirements.

    Args:
        description: Task description to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if description is None:
        description = ""

    if len(description) > 1000:
        return False, "Task description must be 1000 characters or less"

    if any(ord(c) < 32 and c != '\t' and c != '\n' for c in description):
        return False, "Task description cannot contain control characters"

    return True, ""


def validate_task_id(task_id) -> tuple[bool, str]:
    """
    Validate task ID according to requirements.

    Args:
        task_id: Task ID to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check if it's None first
    if task_id is None:
        return False, "Task ID cannot be None"

    # Check if it's actually an integer type (not bool, which is a subclass of int in Python)
    if not isinstance(task_id, int) or isinstance(task_id, bool):
        return False, "Task ID must be an integer"

    if task_id < 1:
        return False, "Task ID must be a positive integer"

    return True, ""


def validate_task_status(status: str) -> tuple[bool, str]:
    """
    Validate task status according to requirements.

    Args:
        status: Task status to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if status not in ["pending", "completed"]:
        return False, "Task status must be either 'pending' or 'completed'"

    return True, ""