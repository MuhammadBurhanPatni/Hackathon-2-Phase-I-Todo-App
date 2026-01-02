"""
Unit tests for the TaskService.
"""
import pytest
from todo_app.services.task_service import TaskService
from todo_app.utils.exceptions import InvalidTaskDataError


class TestTaskService:
    def test_add_task_with_title_only(self):
        """Test adding a task with only a title."""
        service = TaskService()
        task = service.add_task("Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == ""
        assert task.status == "pending"

    def test_add_task_with_title_and_description(self):
        """Test adding a task with title and description."""
        service = TaskService()
        task = service.add_task("Test task", "Test description")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.status == "pending"

    def test_add_task_invalid_title_empty(self):
        """Test that adding a task with empty title raises InvalidTaskDataError."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.add_task("")

    def test_add_task_invalid_title_whitespace(self):
        """Test that adding a task with whitespace-only title raises InvalidTaskDataError."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.add_task("   ")

    def test_add_task_invalid_title_too_long(self):
        """Test that adding a task with title too long raises InvalidTaskDataError."""
        service = TaskService()
        long_title = "a" * 201

        with pytest.raises(InvalidTaskDataError):
            service.add_task(long_title)

    def test_add_task_invalid_description_too_long(self):
        """Test that adding a task with description too long raises InvalidTaskDataError."""
        service = TaskService()
        long_description = "a" * 1001

        with pytest.raises(InvalidTaskDataError):
            service.add_task("Test task", long_description)

    def test_list_tasks_empty(self):
        """Test listing tasks when none exist."""
        service = TaskService()
        tasks = service.list_tasks()

        assert len(tasks) == 0

    def test_list_tasks_with_tasks(self):
        """Test listing tasks when some exist."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")
        tasks = service.list_tasks()

        assert len(tasks) == 2
        assert tasks[0].title == "Task 1"
        assert tasks[1].title == "Task 2"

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

    def test_complete_task_invalid_id(self):
        """Test marking a task with invalid ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.complete_task(-1)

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

    def test_update_task_title_success(self):
        """Test updating task title."""
        service = TaskService()
        task = service.add_task("Old title")

        success = service.update_task(task.id, title="New title")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == "New title"

    def test_update_task_description_success(self):
        """Test updating task description."""
        service = TaskService()
        task = service.add_task("Test task", "Old description")

        success = service.update_task(task.id, description="New description")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.description == "New description"

    def test_update_task_both_fields_success(self):
        """Test updating both title and description."""
        service = TaskService()
        task = service.add_task("Old title", "Old description")

        success = service.update_task(task.id, title="New title", description="New description")

        assert success is True
        updated_task = service.get_task(task.id)
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"

    def test_update_task_not_found(self):
        """Test updating a non-existent task."""
        service = TaskService()

        success = service.update_task(999, title="New title")

        assert success is False

    def test_update_task_invalid_id(self):
        """Test updating a task with invalid ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.update_task(-1, title="New title")

    def test_update_task_invalid_title(self):
        """Test updating a task with invalid title."""
        service = TaskService()
        task = service.add_task("Test task")

        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, title="")  # Empty title should fail

    def test_update_task_invalid_description(self):
        """Test updating a task with invalid description."""
        service = TaskService()
        task = service.add_task("Test task")

        with pytest.raises(InvalidTaskDataError):
            service.update_task(task.id, description="a" * 1001)  # Too long description should fail

    def test_delete_task_success(self):
        """Test deleting a task."""
        service = TaskService()
        task = service.add_task("Test task")

        success = service.delete_task(task.id)

        assert success is True
        # Verify the task no longer exists
        remaining_tasks = service.list_tasks()
        assert len(remaining_tasks) == 0

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task."""
        service = TaskService()

        success = service.delete_task(999)

        assert success is False

    def test_delete_task_invalid_id(self):
        """Test deleting a task with invalid ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.delete_task(-1)

    def test_get_task_success(self):
        """Test getting a task by ID."""
        service = TaskService()
        original_task = service.add_task("Test task")

        retrieved_task = service.get_task(original_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == original_task.title

    def test_get_task_not_found(self):
        """Test getting a non-existent task."""
        service = TaskService()

        retrieved_task = service.get_task(999)

        assert retrieved_task is None

    def test_get_task_invalid_id(self):
        """Test getting a task with invalid ID."""
        service = TaskService()

        with pytest.raises(InvalidTaskDataError):
            service.get_task(-1)