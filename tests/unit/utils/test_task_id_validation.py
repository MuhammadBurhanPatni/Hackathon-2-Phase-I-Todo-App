"""
Unit tests for task ID validation.
Tests for T054: Add validation for valid task IDs and error handling
"""
import pytest
from todo_app.utils.validators import validate_task_id
from todo_app.services.task_service import TaskService
from todo_app.utils.exceptions import InvalidTaskDataError, InvalidTaskIdError, TaskNotFoundError


class TestTaskIdValidation:
    """Test validation for task IDs."""

    def test_valid_task_ids(self):
        """Test that valid task IDs pass validation."""
        # Test positive integers (valid)
        for valid_id in [1, 2, 10, 100, 999, 10000]:
            is_valid, error = validate_task_id(valid_id)
            assert is_valid, f"Task ID {valid_id} should be valid"
            assert error == "", f"Task ID {valid_id} should have no error message"

    def test_invalid_task_ids(self):
        """Test that invalid task IDs fail validation."""
        # Test zero (invalid)
        is_valid, error = validate_task_id(0)
        assert not is_valid
        assert "positive integer" in error

        # Test negative integers (invalid)
        for invalid_id in [-1, -10, -100]:
            is_valid, error = validate_task_id(invalid_id)
            assert not is_valid
            assert "positive integer" in error

        # Test non-integer types (invalid)
        for invalid_id in ["1", 1.5, True, [1], {"id": 1}]:
            is_valid, error = validate_task_id(invalid_id)
            assert not is_valid
            assert "must be an integer" in error

        # Test None (invalid)
        is_valid, error = validate_task_id(None)
        assert not is_valid
        assert "cannot be none" in error.lower()

    def test_task_service_id_validation(self):
        """Test that TaskService properly validates task IDs."""
        service = TaskService()

        # Add a task to work with
        task = service.add_task("Test task")
        valid_id = task.id
        assert valid_id == 1

        # Test valid ID operations
        # Get task with valid ID
        retrieved_task = service.get_task(valid_id)
        assert retrieved_task is not None
        assert retrieved_task.id == valid_id

        # Complete task with valid ID
        success = service.complete_task(valid_id)
        assert success is True

        # Incomplete task with valid ID
        success = service.incomplete_task(valid_id)
        assert success is True

        # Update task with valid ID
        success = service.update_task(valid_id, "Updated title")
        assert success is True

        # Delete task with valid ID
        success = service.delete_task(valid_id)
        assert success is True

    def test_task_service_invalid_id_handling(self):
        """Test that TaskService properly handles invalid task IDs."""
        service = TaskService()

        # Test operations with invalid IDs (should raise InvalidTaskDataError)
        invalid_ids = [0, -1, "invalid", 1.5, None]

        for invalid_id in invalid_ids:
            # Test get_task with invalid ID
            with pytest.raises(InvalidTaskDataError):
                service.get_task(invalid_id)

            # Test complete_task with invalid ID
            with pytest.raises(InvalidTaskDataError):
                service.complete_task(invalid_id)

            # Test incomplete_task with invalid ID
            with pytest.raises(InvalidTaskDataError):
                service.incomplete_task(invalid_id)

            # Test update_task with invalid ID
            with pytest.raises(InvalidTaskDataError):
                service.update_task(invalid_id, "new title")

            # Test delete_task with invalid ID
            with pytest.raises(InvalidTaskDataError):
                service.delete_task(invalid_id)

    def test_task_service_nonexistent_id_handling(self):
        """Test that TaskService properly handles non-existent task IDs."""
        service = TaskService()

        # Add a task to ensure we have at least one task
        task = service.add_task("Test task")
        assert task.id == 1

        # Test operations with non-existent but valid format IDs
        non_existent_id = 999

        # get_task should return None for non-existent ID
        result = service.get_task(non_existent_id)
        assert result is None

        # complete_task should return False for non-existent ID
        success = service.complete_task(non_existent_id)
        assert success is False

        # incomplete_task should return False for non-existent ID
        success = service.incomplete_task(non_existent_id)
        assert success is False

        # update_task should return False for non-existent ID
        success = service.update_task(non_existent_id, "new title")
        assert success is False

        # delete_task should return False for non-existent ID
        success = service.delete_task(non_existent_id)
        assert success is False

    def test_task_id_validation_edge_cases(self):
        """Test edge cases for task ID validation."""
        # Test very large positive integers (should be valid)
        large_id = 2**31 - 1  # Common max for 32-bit signed integers
        is_valid, error = validate_task_id(large_id)
        assert is_valid
        assert error == ""

        # Test with boolean values (should be invalid - True is instance of int in Python but shouldn't be allowed)
        is_valid, error = validate_task_id(True)
        assert not is_valid
        assert "must be an integer" in error

        is_valid, error = validate_task_id(False)
        assert not is_valid
        assert "must be an integer" in error


class TestIntegrationWithCLI:
    """Test integration of ID validation with CLI layer."""

    def test_cli_id_validation(self):
        """Test that CLI properly validates task IDs."""
        from todo_app.cli.main import TodoCLI
        cli = TodoCLI()

        # Test with valid ID format but non-existent task
        # These should fail with resource not found (return code 2), not validation error (return code 1)
        result = cli._handle_complete(type('Args', (), {"id": 999}))
        assert result == 2  # Resource not found, not validation error

        result = cli._handle_incomplete(type('Args', (), {"id": 999}))
        assert result == 2  # Resource not found, not validation error

        result = cli._handle_update(type('Args', (), {"id": 999, "title": "new", "description": None}))
        assert result == 2  # Resource not found, not validation error

        result = cli._handle_delete(type('Args', (), {"id": 999}))
        assert result == 2  # Resource not found, not validation error

        # Test with invalid ID types - these should fail with validation error (return code 1)
        result = cli._handle_complete(type('Args', (), {"id": "invalid"}))
        assert result == 1  # Validation error

        result = cli._handle_incomplete(type('Args', (), {"id": -1}))
        assert result == 1  # Validation error

        result = cli._handle_update(type('Args', (), {"id": 0, "title": "new", "description": None}))
        assert result == 1  # Validation error

        result = cli._handle_delete(type('Args', (), {"id": None}))
        assert result == 1  # Validation error