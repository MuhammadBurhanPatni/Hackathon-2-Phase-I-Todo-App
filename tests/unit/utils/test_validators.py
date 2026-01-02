"""
Unit tests for the validators module.
"""
import pytest
from todo_app.utils.validators import (
    validate_task_title,
    validate_task_description,
    validate_task_id,
    validate_task_status
)


class TestValidateTaskTitle:
    def test_valid_title(self):
        """Test that a valid title passes validation."""
        is_valid, error_msg = validate_task_title("Valid title")

        assert is_valid is True
        assert error_msg == ""

    def test_empty_title(self):
        """Test that an empty title fails validation."""
        is_valid, error_msg = validate_task_title("")

        assert is_valid is False
        assert "cannot be empty" in error_msg.lower()

    def test_whitespace_only_title(self):
        """Test that a whitespace-only title fails validation."""
        is_valid, error_msg = validate_task_title("   ")

        assert is_valid is False
        assert "cannot be empty" in error_msg.lower()

    def test_title_too_long(self):
        """Test that a title longer than 200 characters fails validation."""
        long_title = "a" * 201
        is_valid, error_msg = validate_task_title(long_title)

        assert is_valid is False
        assert "200 characters" in error_msg

    def test_title_minimum_length(self):
        """Test that a title with minimum required length passes validation."""
        is_valid, error_msg = validate_task_title("a")

        assert is_valid is True
        assert error_msg == ""

    def test_title_with_control_chars(self):
        """Test that a title with control characters fails validation."""
        is_valid, error_msg = validate_task_title("Title with \x01 control char")

        assert is_valid is False
        assert "control characters" in error_msg


class TestValidateTaskDescription:
    def test_valid_description(self):
        """Test that a valid description passes validation."""
        is_valid, error_msg = validate_task_description("Valid description")

        assert is_valid is True
        assert error_msg == ""

    def test_none_description(self):
        """Test that None description passes validation."""
        is_valid, error_msg = validate_task_description(None)

        assert is_valid is True
        assert error_msg == ""

    def test_empty_description(self):
        """Test that empty description passes validation."""
        is_valid, error_msg = validate_task_description("")

        assert is_valid is True
        assert error_msg == ""

    def test_description_too_long(self):
        """Test that a description longer than 1000 characters fails validation."""
        long_desc = "a" * 1001
        is_valid, error_msg = validate_task_description(long_desc)

        assert is_valid is False
        assert "1000 characters" in error_msg

    def test_description_with_control_chars(self):
        """Test that a description with control characters fails validation."""
        is_valid, error_msg = validate_task_description("Desc with \x01 control char")

        assert is_valid is False
        assert "control characters" in error_msg


class TestValidateTaskId:
    def test_valid_task_id(self):
        """Test that a valid task ID passes validation."""
        is_valid, error_msg = validate_task_id(1)

        assert is_valid is True
        assert error_msg == ""

    def test_invalid_task_id_type(self):
        """Test that a non-integer task ID fails validation."""
        is_valid, error_msg = validate_task_id("1")

        assert is_valid is False
        assert "must be an integer" in error_msg

    def test_negative_task_id(self):
        """Test that a negative task ID fails validation."""
        is_valid, error_msg = validate_task_id(-1)

        assert is_valid is False
        assert "positive integer" in error_msg

    def test_zero_task_id(self):
        """Test that zero task ID fails validation."""
        is_valid, error_msg = validate_task_id(0)

        assert is_valid is False
        assert "positive integer" in error_msg


class TestValidateTaskStatus:
    def test_valid_pending_status(self):
        """Test that 'pending' status passes validation."""
        is_valid, error_msg = validate_task_status("pending")

        assert is_valid is True
        assert error_msg == ""

    def test_valid_completed_status(self):
        """Test that 'completed' status passes validation."""
        is_valid, error_msg = validate_task_status("completed")

        assert is_valid is True
        assert error_msg == ""

    def test_invalid_status(self):
        """Test that an invalid status fails validation."""
        is_valid, error_msg = validate_task_status("invalid")

        assert is_valid is False
        assert "must be either" in error_msg