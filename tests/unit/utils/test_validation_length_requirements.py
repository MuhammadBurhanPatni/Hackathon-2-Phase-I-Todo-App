"""
Unit tests for specific validation requirements: task title and description length validation.
Tests for T052: Add validation for task title length (1-200 chars)
Tests for T053: Add validation for task description length (0-1000 chars)
"""
import pytest
from todo_app.utils.validators import validate_task_title, validate_task_description
from todo_app.services.task_service import TaskService
from todo_app.utils.exceptions import InvalidTaskDataError


class TestTaskTitleLengthValidation:
    """Test validation for task title length (1-200 chars)."""

    def test_title_minimum_length(self):
        """Test that titles must be at least 1 character."""
        # Test with 1 character (valid)
        is_valid, error = validate_task_title("a")
        assert is_valid
        assert error == ""

        # Test with empty string (invalid)
        is_valid, error = validate_task_title("")
        assert not is_valid
        assert "cannot be empty" in error.lower()

        # Test with whitespace-only (invalid)
        is_valid, error = validate_task_title(" ")
        assert not is_valid
        assert "cannot be empty" in error.lower()

    def test_title_maximum_length(self):
        """Test that titles must be at most 200 characters."""
        # Test with exactly 200 characters (valid)
        valid_title = "a" * 200
        is_valid, error = validate_task_title(valid_title)
        assert is_valid
        assert error == ""

        # Test with 201 characters (invalid)
        invalid_title = "a" * 201
        is_valid, error = validate_task_title(invalid_title)
        assert not is_valid
        assert "200 characters" in error

        # Test with 250 characters (invalid)
        invalid_title = "a" * 250
        is_valid, error = validate_task_title(invalid_title)
        assert not is_valid
        assert "200 characters" in error

        # Test with 1000 characters (invalid)
        invalid_title = "a" * 1000
        is_valid, error = validate_task_title(invalid_title)
        assert not is_valid
        assert "200 characters" in error

    def test_title_validation_in_task_service(self):
        """Test that TaskService enforces title length validation."""
        service = TaskService()

        # Test adding task with valid title (1 character)
        task = service.add_task("a")
        assert task.title == "a"

        # Test adding task with valid title (200 characters)
        valid_title = "a" * 200
        task = service.add_task(valid_title)
        assert task.title == valid_title

        # Test adding task with title that's too short (empty)
        with pytest.raises(InvalidTaskDataError):
            service.add_task("")

        # Test adding task with title that's too long (201 characters)
        with pytest.raises(InvalidTaskDataError):
            service.add_task("a" * 201)

        # Test updating task with valid title
        task = service.add_task("original title")
        success = service.update_task(task.id, "a")  # 1 char
        assert success

        # Test updating task with title that's too long
        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, "a" * 201)


class TestTaskDescriptionLengthValidation:
    """Test validation for task description length (0-1000 chars)."""

    def test_description_minimum_length(self):
        """Test that descriptions can be 0 characters (empty)."""
        # Test with empty string (valid)
        is_valid, error = validate_task_description("")
        assert is_valid
        assert error == ""

        # Test with None (valid - gets converted to empty string)
        is_valid, error = validate_task_description(None)
        assert is_valid
        assert error == ""

    def test_description_maximum_length(self):
        """Test that descriptions must be at most 1000 characters."""
        # Test with exactly 1000 characters (valid)
        valid_desc = "a" * 1000
        is_valid, error = validate_task_description(valid_desc)
        assert is_valid
        assert error == ""

        # Test with 1001 characters (invalid)
        invalid_desc = "a" * 1001
        is_valid, error = validate_task_description(invalid_desc)
        assert not is_valid
        assert "1000 characters" in error

        # Test with 1500 characters (invalid)
        invalid_desc = "a" * 1500
        is_valid, error = validate_task_description(invalid_desc)
        assert not is_valid
        assert "1000 characters" in error

        # Test with 2000 characters (invalid)
        invalid_desc = "a" * 2000
        is_valid, error = validate_task_description(invalid_desc)
        assert not is_valid
        assert "1000 characters" in error

    def test_description_validation_in_task_service(self):
        """Test that TaskService enforces description length validation."""
        service = TaskService()

        # Test adding task with empty description (valid)
        task = service.add_task("title", "")
        assert task.description == ""

        # Test adding task with None description (valid)
        task = service.add_task("title", None)
        assert task.description == ""

        # Test adding task with long description (1000 chars - valid)
        long_desc = "a" * 1000
        task = service.add_task("title", long_desc)
        assert task.description == long_desc

        # Test adding task with description that's too long (1001 chars)
        with pytest.raises(InvalidTaskDataError):
            service.add_task("title", "a" * 1001)

        # Test updating task with valid description
        task = service.add_task("original title")
        success = service.update_task(task.id, description="valid description")
        assert success

        # Test updating task with description that's too long
        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, description="a" * 1001)


class TestCombinedTitleAndDescriptionValidation:
    """Test combined validation of title and description lengths."""

    def test_valid_combinations(self):
        """Test valid combinations of title and description lengths."""
        service = TaskService()

        # Valid: short title, short description
        task = service.add_task("a", "b")
        assert task.title == "a"
        assert task.description == "b"

        # Valid: max title, max description
        max_title = "a" * 200
        max_desc = "b" * 1000
        task = service.add_task(max_title, max_desc)
        assert task.title == max_title
        assert task.description == max_desc

        # Valid: max title, empty description
        max_title = "a" * 200
        task = service.add_task(max_title, "")
        assert task.title == max_title
        assert task.description == ""

        # Valid: short title, max description
        max_desc = "b" * 1000
        task = service.add_task("short", max_desc)
        assert task.title == "short"
        assert task.description == max_desc

    def test_invalid_combinations(self):
        """Test invalid combinations of title and description lengths."""
        service = TaskService()

        # Invalid: title too long, regardless of description
        with pytest.raises(InvalidTaskDataError):
            service.add_task("a" * 201, "valid description")

        with pytest.raises(InvalidTaskDataError):
            service.add_task("a" * 201, "")  # Even with empty description

        with pytest.raises(InvalidTaskDataError):
            service.add_task("a" * 201, "b" * 1000)  # Even with max valid description

        # Invalid: description too long, regardless of title
        with pytest.raises(InvalidTaskDataError):
            service.add_task("valid title", "a" * 1001)

        with pytest.raises(InvalidTaskDataError):
            service.add_task("a", "a" * 1001)  # Even with valid short title

        with pytest.raises(InvalidTaskDataError):
            service.add_task("a" * 200, "a" * 1001)  # Even with max valid title