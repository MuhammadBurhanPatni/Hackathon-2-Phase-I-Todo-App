"""
Unit tests for the exceptions module.
"""
import pytest
from todo_app.utils.exceptions import (
    TaskError,
    TaskNotFoundError,
    InvalidTaskDataError,
    InvalidTaskIdError
)


class TestTaskError:
    def test_task_error_is_base_exception(self):
        """Test that TaskError is a subclass of Exception."""
        error = TaskError("Test message")

        assert isinstance(error, Exception)
        assert str(error) == "Test message"


class TestTaskNotFoundError:
    def test_task_not_found_error(self):
        """Test TaskNotFoundError creation and properties."""
        error = TaskNotFoundError(123)

        assert isinstance(error, TaskError)
        assert error.task_id == 123
        assert str(error) == "Task with ID 123 not found"


class TestInvalidTaskDataError:
    def test_invalid_task_data_error(self):
        """Test InvalidTaskDataError creation and properties."""
        error = InvalidTaskDataError("Invalid data provided")

        assert isinstance(error, TaskError)
        assert error.message == "Invalid data provided"
        assert str(error) == "Invalid data provided"


class TestInvalidTaskIdError:
    def test_invalid_task_id_error(self):
        """Test InvalidTaskIdError creation and properties."""
        error = InvalidTaskIdError(456, "Custom error message")

        assert isinstance(error, TaskError)
        assert error.task_id == 456
        assert error.message == "Custom error message"
        assert str(error) == "Custom error message: 456"

    def test_invalid_task_id_error_default_message(self):
        """Test InvalidTaskIdError with default message."""
        error = InvalidTaskIdError(789)

        assert isinstance(error, TaskError)
        assert error.task_id == 789
        assert error.message == "Invalid task ID"
        assert str(error) == "Invalid task ID: 789"