"""
Unit tests for validation edge cases and comprehensive input validation.
Tests for T050: Add validation tests for edge cases in tests/unit/
"""
import pytest
from todo_app.utils.validators import (
    validate_task_title,
    validate_task_description,
    validate_task_id,
    validate_task_status
)
from todo_app.utils.exceptions import InvalidTaskDataError, InvalidTaskIdError


class TestValidationEdgeCases:
    def test_validate_task_title_edge_cases(self):
        """Test validation of task titles with edge cases."""
        # Test empty string
        is_valid, error = validate_task_title("")
        assert not is_valid
        assert "cannot be empty" in error.lower()

        # Test whitespace-only string
        is_valid, error = validate_task_title("   ")
        assert not is_valid
        assert "cannot be empty" in error.lower()

        # Test string with only tabs and newlines
        is_valid, error = validate_task_title("\t\n")
        assert not is_valid
        assert "cannot be empty" in error.lower()

        # Test string that becomes empty after stripping
        is_valid, error = validate_task_title(" \t \n ")
        assert not is_valid
        assert "cannot be empty after trimming" in error

        # Test exactly 200 characters (valid)
        valid_title = "a" * 200
        is_valid, error = validate_task_title(valid_title)
        assert is_valid
        assert error == ""

        # Test 201 characters (invalid)
        invalid_title = "a" * 201
        is_valid, error = validate_task_title(invalid_title)
        assert not is_valid
        assert "200 characters" in error

        # Test with control characters (invalid)
        is_valid, error = validate_task_title("title\x01")
        assert not is_valid
        assert "control characters" in error

        # Test with valid characters including tabs and newlines
        is_valid, error = validate_task_title("title\twith\nnewlines")
        assert is_valid

    def test_validate_task_description_edge_cases(self):
        """Test validation of task descriptions with edge cases."""
        # Test exactly 1000 characters (valid)
        valid_desc = "a" * 1000
        is_valid, error = validate_task_description(valid_desc)
        assert is_valid
        assert error == ""

        # Test 1001 characters (invalid)
        invalid_desc = "a" * 1001
        is_valid, error = validate_task_description(invalid_desc)
        assert not is_valid
        assert "1000 characters" in error

        # Test with control characters (invalid)
        is_valid, error = validate_task_description("desc\x01")
        assert not is_valid
        assert "control characters" in error

        # Test with valid characters including tabs and newlines
        is_valid, error = validate_task_description("desc\twith\nnewlines")
        assert is_valid

        # Test None (should be valid as it gets converted to empty string)
        is_valid, error = validate_task_description(None)
        assert is_valid

        # Test empty string (should be valid)
        is_valid, error = validate_task_description("")
        assert is_valid

    def test_validate_task_id_edge_cases(self):
        """Test validation of task IDs with edge cases."""
        # Test valid ID
        is_valid, error = validate_task_id(1)
        assert is_valid
        assert error == ""

        # Test zero (invalid)
        is_valid, error = validate_task_id(0)
        assert not is_valid
        assert "positive integer" in error

        # Test negative (invalid)
        is_valid, error = validate_task_id(-1)
        assert not is_valid
        assert "positive integer" in error

        # Test string (invalid)
        is_valid, error = validate_task_id("1")
        assert not is_valid
        assert "must be an integer" in error

        # Test float (invalid)
        is_valid, error = validate_task_id(1.5)
        assert not is_valid
        assert "must be an integer" in error

        # Test None (invalid)
        is_valid, error = validate_task_id(None)
        assert not is_valid
        assert "cannot be none" in error.lower()

        # Test boolean (invalid - it's an instance of int in Python but should be rejected)
        is_valid, error = validate_task_id(True)
        assert not is_valid
        assert "must be an integer" in error

    def test_validate_task_status_edge_cases(self):
        """Test validation of task status with edge cases."""
        # Test valid statuses
        for status in ["pending", "completed"]:
            is_valid, error = validate_task_status(status)
            assert is_valid
            assert error == ""

        # Test invalid status
        is_valid, error = validate_task_status("invalid")
        assert not is_valid
        assert "must be either" in error

        # Test None (invalid)
        is_valid, error = validate_task_status(None)
        assert not is_valid

        # Test empty string (invalid)
        is_valid, error = validate_task_status("")
        assert not is_valid
        assert "must be either" in error

        # Test case-sensitive (invalid)
        is_valid, error = validate_task_status("Pending")
        assert not is_valid
        assert "must be either" in error


class TestIntegrationValidationInServices:
    """Test that validation is properly applied in service methods."""

    def test_task_service_validation_with_edge_cases(self):
        """Test that TaskService properly validates inputs."""
        from todo_app.services.task_service import TaskService
        service = TaskService()

        # Test adding task with empty title
        with pytest.raises(InvalidTaskDataError):
            service.add_task("")

        # Test adding task with whitespace-only title
        with pytest.raises(InvalidTaskDataError):
            service.add_task("   ")

        # Test adding task with title that's too long
        with pytest.raises(InvalidTaskDataError):
            service.add_task("a" * 201)

        # Test updating task with invalid ID type
        with pytest.raises(InvalidTaskDataError):
            service.update_task("invalid", "new title")

        # Test updating task with negative ID
        with pytest.raises(InvalidTaskDataError):
            service.update_task(-1, "new title")

        # Test updating task with zero ID
        with pytest.raises(InvalidTaskDataError):
            service.update_task(0, "new title")

        # Test completing task with invalid ID type
        with pytest.raises(InvalidTaskDataError):
            service.complete_task("invalid")

        # Test deleting task with invalid ID type
        with pytest.raises(InvalidTaskDataError):
            service.delete_task("invalid")


class TestCLIErrorHandling:
    """Test CLI error handling for edge cases."""

    def test_cli_validation_edge_cases(self):
        """Test CLI handles validation edge cases properly."""
        from todo_app.cli.main import TodoCLI
        cli = TodoCLI()

        # Test add command with empty title
        result = cli._handle_add(type('Args', (), {"title": "", "description": None}))
        assert result == 1  # Should return error code

        # Test add command with whitespace-only title
        result = cli._handle_add(type('Args', (), {"title": "   ", "description": None}))
        assert result == 1  # Should return error code

        # Test add command with title that's too long
        result = cli._handle_add(type('Args', (), {"title": "a" * 201, "description": None}))
        assert result == 1  # Should return error code

        # Test update command with invalid ID type (this would be caught by argparse in real usage)
        # but let's test the handler directly
        result = cli._handle_update(type('Args', (), {"id": "invalid", "title": "new title", "description": None}))
        assert result == 1  # Should return error code

        # Test complete command with invalid ID
        result = cli._handle_complete(type('Args', (), {"id": "invalid"}))
        assert result == 1  # Should return error code