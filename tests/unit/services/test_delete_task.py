"""
Unit tests for the delete_task functionality in TaskService.
"""
import pytest
from todo_app.services.task_service import TaskService
from todo_app.utils.exceptions import InvalidTaskDataError


class TestDeleteTask:
    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        service = TaskService()
        task = service.add_task("Test task")

        success = service.delete_task(task.id)

        assert success is True
        # Verify the task no longer exists
        deleted_task = service.get_task(task.id)
        assert deleted_task is None

        # Verify the task list is empty
        tasks = service.list_tasks()
        assert len(tasks) == 0

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task."""
        service = TaskService()

        success = service.delete_task(999)

        assert success is False

    def test_delete_task_invalid_id_negative(self):
        """Test deleting a task with negative ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.delete_task(-1)

    def test_delete_task_invalid_id_zero(self):
        """Test deleting a task with zero ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.delete_task(0)

    def test_delete_task_with_multiple_tasks(self):
        """Test deleting one task among multiple tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Verify all tasks exist initially
        all_tasks = service.list_tasks()
        assert len(all_tasks) == 3

        # Delete task 2
        success = service.delete_task(task2.id)
        assert success is True

        # Verify task 2 is gone but others remain
        remaining_tasks = service.list_tasks()
        assert len(remaining_tasks) == 2

        # Verify specific tasks
        assert service.get_task(task1.id) is not None
        assert service.get_task(task2.id) is None
        assert service.get_task(task3.id) is not None

    def test_delete_all_tasks(self):
        """Test deleting all tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Delete all tasks
        assert service.delete_task(task1.id) is True
        assert service.delete_task(task2.id) is True
        assert service.delete_task(task3.id) is True

        # Verify no tasks remain
        remaining_tasks = service.list_tasks()
        assert len(remaining_tasks) == 0

    def test_delete_task_then_add_new(self):
        """Test deleting a task and then adding a new one (ID sequence)."""
        service = TaskService()
        original_task = service.add_task("Original task")

        # Verify the original task ID
        assert original_task.id == 1

        # Delete the task
        success = service.delete_task(original_task.id)
        assert success is True

        # Add a new task - it should get the next ID
        new_task = service.add_task("New task")
        assert new_task.id == 2  # IDs should increment, not reuse

        # Verify only the new task exists
        tasks = service.list_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == 2
        assert tasks[0].title == "New task"

    def test_delete_task_preserves_other_task_ids(self):
        """Test that deleting a task doesn't affect the IDs of other tasks."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Verify initial IDs
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

        # Delete task 2
        service.delete_task(task2.id)

        # Add a new task - it should get the next available ID
        task4 = service.add_task("Task 4")
        assert task4.id == 4  # Should be 4, not reusing 2

        # Verify that existing task IDs are preserved
        assert service.get_task(task1.id) is not None
        assert service.get_task(task2.id) is None
        assert service.get_task(task3.id) is not None
        assert service.get_task(task4.id) is not None

    def test_delete_task_with_different_properties(self):
        """Test deleting tasks with different statuses, titles, and descriptions."""
        service = TaskService()
        task1 = service.add_task("Pending task", "Description 1")
        task2 = service.add_task("Completed task", "Description 2")
        service.complete_task(task2.id)  # Mark second task as complete

        # Verify initial states
        assert service.get_task(task1.id).status == "pending"
        assert service.get_task(task2.id).status == "completed"

        # Delete the completed task
        success = service.delete_task(task2.id)
        assert success is True

        # Verify only the pending task remains
        remaining_tasks = service.list_tasks()
        assert len(remaining_tasks) == 1
        assert remaining_tasks[0].id == 1
        assert remaining_tasks[0].status == "pending"

    def test_delete_task_id_validation_string(self):
        """Test deleting a task with string ID instead of integer."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.delete_task("1")

    def test_delete_task_id_validation_float(self):
        """Test deleting a task with float ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.delete_task(1.5)

    def test_delete_same_task_twice(self):
        """Test attempting to delete the same task twice."""
        service = TaskService()
        task = service.add_task("Test task")

        # Delete the task first time
        first_delete = service.delete_task(task.id)
        assert first_delete is True

        # Try to delete the same task again
        second_delete = service.delete_task(task.id)
        assert second_delete is False  # Should return False since task doesn't exist

    def test_delete_task_then_verify_list(self):
        """Test that after deleting a task, list_tasks reflects the change."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        # Verify initial list
        initial_tasks = service.list_tasks()
        assert len(initial_tasks) == 3

        # Delete one task
        service.delete_task(task2.id)

        # Verify updated list
        updated_tasks = service.list_tasks()
        assert len(updated_tasks) == 2

        # Verify the correct task was removed
        task_ids = [task.id for task in updated_tasks]
        assert 1 in task_ids  # task1
        assert 2 not in task_ids  # task2 (deleted)
        assert 3 in task_ids  # task3