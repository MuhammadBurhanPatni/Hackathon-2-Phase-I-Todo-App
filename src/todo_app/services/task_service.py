"""
Business logic for task operations.
Implements the core functionality for managing tasks according to requirements.
"""
from typing import Optional
from todo_app.models.task_list import TaskList
from todo_app.models.task import Task
from todo_app.utils.validators import validate_task_title, validate_task_description
from todo_app.utils.exceptions import InvalidTaskDataError, TaskNotFoundError, InvalidTaskIdError


class TaskService:
    """
    Service class that handles business logic for task operations.
    Uses TaskList for data storage and validation functions for input validation.
    """

    def __init__(self):
        """Initialize the TaskService with an in-memory TaskList."""
        self._task_list = TaskList()

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task with title and optional description.

        Args:
            title: Task title (required, 1-200 characters)
            description: Task description (optional, 0-1000 characters)

        Returns:
            The newly created Task object with assigned ID and initial "pending" status

        Raises:
            InvalidTaskDataError: If title or description validation fails
        """
        # Validate title
        is_valid, error_msg = validate_task_title(title)
        if not is_valid:
            raise InvalidTaskDataError(error_msg)

        # Validate description if provided
        if description is not None:
            is_valid, error_msg = validate_task_description(description)
            if not is_valid:
                raise InvalidTaskDataError(error_msg)

        # Add the task to the list
        return self._task_list.add_task(title, description)

    def list_tasks(self) -> list:
        """
        Get all tasks in the system.

        Returns:
            List of all Task objects
        """
        return self._task_list.list_tasks()

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            The next ID that will be assigned to a new task
        """
        return self._task_list.get_next_id()

    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: ID of the task to mark as complete

        Returns:
            True if task was found and marked complete, False otherwise

        Raises:
            InvalidTaskDataError: If task_id validation fails
        """
        from todo_app.utils.validators import validate_task_id

        # Validate task_id
        is_valid, error_msg = validate_task_id(task_id)
        if not is_valid:
            raise InvalidTaskDataError(error_msg)

        return self._task_list.complete_task(task_id)

    def incomplete_task(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark as incomplete

        Returns:
            True if task was found and marked incomplete, False otherwise

        Raises:
            InvalidTaskDataError: If task_id validation fails
        """
        from todo_app.utils.validators import validate_task_id

        # Validate task_id
        is_valid, error_msg = validate_task_id(task_id)
        if not is_valid:
            raise InvalidTaskDataError(error_msg)

        return self._task_list.incomplete_task(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None) -> bool:
        """
        Update task title and/or description.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if task was found and updated, False otherwise

        Raises:
            InvalidTaskDataError: If validation fails
        """
        from todo_app.utils.validators import validate_task_id

        # Validate task_id
        is_valid, error_msg = validate_task_id(task_id)
        if not is_valid:
            raise InvalidTaskDataError(error_msg)

        # Validate title if provided
        if title is not None:
            is_valid, error_msg = validate_task_title(title)
            if not is_valid:
                raise InvalidTaskDataError(error_msg)

        # Validate description if provided
        if description is not None:
            is_valid, error_msg = validate_task_description(description)
            if not is_valid:
                raise InvalidTaskDataError(error_msg)

        # Update the task
        return self._task_list.update_task(task_id, title=title, description=description)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was found and deleted, False otherwise

        Raises:
            InvalidTaskDataError: If task_id validation fails
        """
        from todo_app.utils.validators import validate_task_id

        # Validate task_id
        is_valid, error_msg = validate_task_id(task_id)
        if not is_valid:
            raise InvalidTaskDataError(error_msg)

        return self._task_list.delete_task(task_id)

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            Task object if found, None otherwise

        Raises:
            InvalidTaskDataError: If task_id validation fails
        """
        from todo_app.utils.validators import validate_task_id

        # Validate task_id
        is_valid, error_msg = validate_task_id(task_id)
        if not is_valid:
            raise InvalidTaskDataError(error_msg)

        return self._task_list.get_task(task_id)

    def clear_all_tasks(self):
        """
        Clear all tasks from memory and reset the ID counter.
        Used for cleanup on application exit.
        """
        self._task_list.clear_all_tasks()