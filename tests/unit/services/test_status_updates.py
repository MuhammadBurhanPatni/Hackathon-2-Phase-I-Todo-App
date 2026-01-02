"""
Unit tests for the status update functionality in TaskService.
Tests complete_task and incomplete_task methods.
"""
import pytest
from todo_app.services.task_service import TaskService
from todo_app.utils.exceptions import InvalidTaskDataError


class TestStatusUpdates:
    def test_complete_task_success(self):
        """Test marking a task as complete."""
        service = TaskService()
        task = service.add_task("Test task")

        success = service.complete_task(task.id)

        assert success is True
        # Verify the task status was updated by getting it again
        updated_task = service.get_task(task.id)
        assert updated_task.status == "completed"

    def test_complete_task_not_found(self):
        """Test marking a non-existent task as complete."""
        service = TaskService()

        success = service.complete_task(999)

        assert success is False

    def test_complete_task_invalid_id_negative(self):
        """Test marking a task with negative ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.complete_task(-1)

    def test_complete_task_invalid_id_zero(self):
        """Test marking a task with zero ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.complete_task(0)

    def test_complete_task_already_completed(self):
        """Test marking an already completed task as complete."""
        service = TaskService()
        task = service.add_task("Test task")
        service.complete_task(task.id)  # Mark as complete first

        success = service.complete_task(task.id)  # Try to mark as complete again

        assert success is True  # Should still return True
        updated_task = service.get_task(task.id)
        assert updated_task.status == "completed"  # Should remain completed

    def test_incomplete_task_success(self):
        """Test marking a task as incomplete."""
        service = TaskService()
        task = service.add_task("Test task")
        service.complete_task(task.id)  # First mark as complete

        success = service.incomplete_task(task.id)

        assert success is True
        # Verify the task status was updated by getting it again
        updated_task = service.get_task(task.id)
        assert updated_task.status == "pending"

    def test_incomplete_task_not_found(self):
        """Test marking a non-existent task as incomplete."""
        service = TaskService()

        success = service.incomplete_task(999)

        assert success is False

    def test_incomplete_task_invalid_id_negative(self):
        """Test marking a task with negative ID as incomplete."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.incomplete_task(-1)

    def test_incomplete_task_invalid_id_zero(self):
        """Test marking a task with zero ID as incomplete."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.incomplete_task(0)

    def test_incomplete_task_already_pending(self):
        """Test marking an already pending task as incomplete."""
        service = TaskService()
        task = service.add_task("Test task")

        success = service.incomplete_task(task.id)  # Task is already pending

        assert success is True  # Should still return True
        updated_task = service.get_task(task.id)
        assert updated_task.status == "pending"  # Should remain pending

    def test_complete_and_incomplete_chaining(self):
        """Test that tasks can be marked complete and incomplete multiple times."""
        service = TaskService()
        task = service.add_task("Test task")

        # Start as pending
        assert service.get_task(task.id).status == "pending"

        # Mark as complete
        service.complete_task(task.id)
        assert service.get_task(task.id).status == "completed"

        # Mark as incomplete
        service.incomplete_task(task.id)
        assert service.get_task(task.id).status == "pending"

        # Mark as complete again
        service.complete_task(task.id)
        assert service.get_task(task.id).status == "completed"

        # Mark as incomplete again
        service.incomplete_task(task.id)
        assert service.get_task(task.id).status == "pending"

    def test_multiple_tasks_status_updates(self):
        """Test that status updates work correctly with multiple tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Mark only task 2 as complete
        service.complete_task(task2.id)

        # Check all tasks' statuses
        assert service.get_task(task1.id).status == "pending"
        assert service.get_task(task2.id).status == "completed"
        assert service.get_task(task3.id).status == "pending"

        # Mark task 3 as complete
        service.complete_task(task3.id)

        # Check all tasks' statuses again
        assert service.get_task(task1.id).status == "pending"
        assert service.get_task(task2.id).status == "completed"
        assert service.get_task(task3.id).status == "completed"

        # Mark task 2 as incomplete
        service.incomplete_task(task2.id)

        # Check all tasks' statuses again
        assert service.get_task(task1.id).status == "pending"
        assert service.get_task(task2.id).status == "pending"
        assert service.get_task(task3.id).status == "completed"

    def test_complete_task_id_validation(self):
        """Test that complete_task properly validates task ID."""
        service = TaskService()

        # Test with string instead of int
        with pytest.raises(InvalidTaskDataError):
            service.complete_task("1")

        # Test with float
        with pytest.raises(InvalidTaskDataError):
            service.complete_task(1.5)

    def test_incomplete_task_id_validation(self):
        """Test that incomplete_task properly validates task ID."""
        service = TaskService()

        # Test with string instead of int
        with pytest.raises(InvalidTaskDataError):
            service.incomplete_task("1")

        # Test with float
        with pytest.raises(InvalidTaskDataError):
            service.incomplete_task(1.5)