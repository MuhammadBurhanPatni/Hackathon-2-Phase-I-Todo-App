"""
Unit tests for the update_task functionality in TaskService.
"""
import pytest
from todo_app.services.task_service import TaskService
from todo_app.utils.exceptions import InvalidTaskDataError


class TestUpdateTask:
    def test_update_task_title_success(self):
        """Test updating task title successfully."""
        service = TaskService()
        task = service.add_task("Old title", "Old description")

        success = service.update_task(task.id, title="New title")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == "New title"
        assert updated_task.description == "Old description"  # Should remain unchanged

    def test_update_task_description_success(self):
        """Test updating task description successfully."""
        service = TaskService()
        task = service.add_task("Old title", "Old description")

        success = service.update_task(task.id, description="New description")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == "Old title"  # Should remain unchanged
        assert updated_task.description == "New description"

    def test_update_task_both_fields_success(self):
        """Test updating both title and description successfully."""
        service = TaskService()
        task = service.add_task("Old title", "Old description")

        success = service.update_task(task.id, title="New title", description="New description")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"

    def test_update_task_title_only(self):
        """Test updating only the title, leaving description unchanged."""
        service = TaskService()
        task = service.add_task("Old title", "Original description")

        success = service.update_task(task.id, title="Updated title")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == "Updated title"
        assert updated_task.description == "Original description"

    def test_update_task_description_only(self):
        """Test updating only the description, leaving title unchanged."""
        service = TaskService()
        task = service.add_task("Original title", "Old description")

        success = service.update_task(task.id, description="Updated description")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == "Original title"
        assert updated_task.description == "Updated description"

    def test_update_task_not_found(self):
        """Test updating a non-existent task."""
        service = TaskService()

        success = service.update_task(999, title="New title")

        assert success is False

    def test_update_task_invalid_id_negative(self):
        """Test updating a task with negative ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.update_task(-1, title="New title")

    def test_update_task_invalid_id_zero(self):
        """Test updating a task with zero ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.update_task(0, title="New title")

    def test_update_task_invalid_title_empty(self):
        """Test updating a task with empty title."""
        service = TaskService()
        task = service.add_task("Original title")

        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, title="")

    def test_update_task_invalid_title_whitespace_only(self):
        """Test updating a task with whitespace-only title."""
        service = TaskService()
        task = service.add_task("Original title")

        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, title="   ")

    def test_update_task_invalid_title_too_long(self):
        """Test updating a task with title that's too long."""
        service = TaskService()
        task = service.add_task("Original title")
        long_title = "a" * 201  # One character over the limit

        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, title=long_title)

    def test_update_task_invalid_description_too_long(self):
        """Test updating a task with description that's too long."""
        service = TaskService()
        task = service.add_task("Original title")
        long_description = "a" * 1001  # One character over the limit

        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, description=long_description)

    def test_update_task_no_changes_specified(self):
        """Test updating a task without specifying title or description."""
        service = TaskService()
        task = service.add_task("Original title", "Original description")

        # This should update nothing but still return True if the task exists
        success = service.update_task(task.id)

        assert success is True  # Task exists, so operation is considered successful
        unchanged_task = service.get_task(task.id)
        assert unchanged_task.title == "Original title"
        assert unchanged_task.description == "Original description"

    def test_update_task_with_same_values(self):
        """Test updating a task with the same values."""
        service = TaskService()
        task = service.add_task("Original title", "Original description")

        success = service.update_task(task.id, title="Original title", description="Original description")

        assert success is True
        same_task = service.get_task(task.id)
        assert same_task.title == "Original title"
        assert same_task.description == "Original description"

    def test_update_multiple_tasks(self):
        """Test updating different tasks independently."""
        service = TaskService()
        task1 = service.add_task("Task 1", "Desc 1")
        task2 = service.add_task("Task 2", "Desc 2")
        task3 = service.add_task("Task 3", "Desc 3")

        # Update only task 2
        success = service.update_task(task2.id, title="Updated Task 2", description="Updated Desc 2")

        assert success is True

        # Check that only task 2 was updated
        updated_task2 = service.get_task(task2.id)
        assert updated_task2.title == "Updated Task 2"
        assert updated_task2.description == "Updated Desc 2"

        # Check that other tasks remain unchanged
        original_task1 = service.get_task(task1.id)
        assert original_task1.title == "Task 1"
        assert original_task1.description == "Desc 1"

        original_task3 = service.get_task(task3.id)
        assert original_task3.title == "Task 3"
        assert original_task3.description == "Desc 3"

    def test_update_task_with_special_characters(self):
        """Test updating a task with special characters in title and description."""
        service = TaskService()
        task = service.add_task("Old title", "Old description")

        special_title = "New title with special chars: !@#$%^&*()"
        special_description = "New description with special chars: []{}|;:<>?/"

        success = service.update_task(task.id, title=special_title, description=special_description)

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == special_title
        assert updated_task.description == special_description

    def test_update_task_with_unicode_characters(self):
        """Test updating a task with unicode characters."""
        service = TaskService()
        task = service.add_task("Old title", "Old description")

        unicode_title = "New title with unicode: café 🌟"
        unicode_description = "New description with unicode: résumé 📝"

        success = service.update_task(task.id, title=unicode_title, description=unicode_description)

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == unicode_title
        assert updated_task.description == unicode_description