"""
Unit tests specifically for Task model creation and validation within the service layer.
"""
import pytest
from todo_app.services.task_service import TaskService
from todo_app.models.task import Task
from todo_app.utils.exceptions import InvalidTaskDataError


class TestTaskCreationValidation:
    def test_task_creation_with_valid_data(self):
        """Test that Task objects are created correctly with valid data."""
        service = TaskService()
        task = service.add_task("Valid task title", "Valid description")

        # Verify the task was created with correct attributes
        assert isinstance(task, Task)
        assert task.id == 1  # First task should have ID 1
        assert task.title == "Valid task title"
        assert task.description == "Valid description"
        assert task.status == "pending"  # Default status should be pending

    def test_task_creation_with_minimal_valid_data(self):
        """Test that Task objects are created correctly with minimal valid data."""
        service = TaskService()
        task = service.add_task("A")  # Minimum valid title

        assert isinstance(task, Task)
        assert task.id == 1
        assert task.title == "A"
        assert task.description == ""
        assert task.status == "pending"

    def test_task_creation_generates_sequential_ids(self):
        """Test that Task objects are created with sequential IDs."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_task_creation_default_description(self):
        """Test that Task objects have empty string as default description."""
        service = TaskService()
        task = service.add_task("Test task")

        assert task.description == ""

    def test_task_creation_default_status(self):
        """Test that Task objects have 'pending' as default status."""
        service = TaskService()
        task = service.add_task("Test task")

        assert task.status == "pending"

    def test_task_creation_with_none_description(self):
        """Test that passing None as description results in empty string."""
        service = TaskService()
        task = service.add_task("Test task", None)

        assert task.description == ""

    def test_task_creation_with_empty_description(self):
        """Test that passing empty string as description works."""
        service = TaskService()
        task = service.add_task("Test task", "")

        assert task.description == ""

    def test_task_creation_with_long_valid_description(self):
        """Test that Task objects can be created with a long but valid description."""
        service = TaskService()
        long_desc = "a" * 1000  # Maximum allowed description length
        task = service.add_task("Test task", long_desc)

        assert task.description == long_desc

    def test_task_creation_fails_with_invalid_title_empty(self):
        """Test that Task creation fails with empty title."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.add_task("")

    def test_task_creation_fails_with_invalid_title_whitespace_only(self):
        """Test that Task creation fails with whitespace-only title."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.add_task("   ")

    def test_task_creation_fails_with_invalid_title_too_short(self):
        """Test that Task creation fails with title that's too short."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.add_task("")  # Empty string

    def test_task_creation_fails_with_invalid_title_too_long(self):
        """Test that Task creation fails with title that's too long."""
        service = TaskService()
        long_title = "a" * 201  # One character over the limit

        with pytest.raises(InvalidTaskDataError):
            service.add_task(long_title)

    def test_task_creation_fails_with_invalid_description_too_long(self):
        """Test that Task creation fails with description that's too long."""
        service = TaskService()
        long_desc = "a" * 1001  # One character over the limit

        with pytest.raises(InvalidTaskDataError):
            service.add_task("Valid title", long_desc)

    def test_task_creation_with_special_characters_in_title(self):
        """Test that Task creation works with special characters in title."""
        service = TaskService()
        special_title = "Task with special chars: !@#$%^&*()"
        task = service.add_task(special_title)

        assert task.title == special_title

    def test_task_creation_with_special_characters_in_description(self):
        """Test that Task creation works with special characters in description."""
        service = TaskService()
        special_desc = "Description with special chars: !@#$%^&*()"
        task = service.add_task("Test task", special_desc)

        assert task.description == special_desc

    def test_task_creation_with_unicode_characters(self):
        """Test that Task creation works with Unicode characters."""
        service = TaskService()
        unicode_title = "Task with unicode: café 🌟"
        unicode_desc = "Description with unicode: résumé 📝"
        task = service.add_task(unicode_title, unicode_desc)

        assert task.title == unicode_title
        assert task.description == unicode_desc