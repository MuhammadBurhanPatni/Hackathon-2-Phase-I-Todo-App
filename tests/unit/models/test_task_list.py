"""
Unit tests for the TaskList model.
"""
import pytest
from todo_app.models.task_list import TaskList
from todo_app.models.task import Task


class TestTaskList:
    def test_initialization(self):
        """Test that TaskList initializes with empty list and ID counter at 1."""
        task_list = TaskList()

        assert len(task_list.list_tasks()) == 0
        assert task_list.get_next_id() == 1

    def test_add_task(self):
        """Test adding a task to the list."""
        task_list = TaskList()
        task = task_list.add_task("Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.status == "pending"
        assert len(task_list.list_tasks()) == 1

    def test_add_task_with_description(self):
        """Test adding a task with description."""
        task_list = TaskList()
        task = task_list.add_task("Test task", "Test description")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.status == "pending"
        assert len(task_list.list_tasks()) == 1

    def test_get_task_exists(self):
        """Test retrieving an existing task."""
        task_list = TaskList()
        added_task = task_list.add_task("Test task")

        retrieved_task = task_list.get_task(added_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title

    def test_get_task_not_exists(self):
        """Test retrieving a non-existing task."""
        task_list = TaskList()

        retrieved_task = task_list.get_task(999)

        assert retrieved_task is None

    def test_update_task_title(self):
        """Test updating task title."""
        task_list = TaskList()
        task = task_list.add_task("Old title")

        success = task_list.update_task(task.id, title="New title")

        assert success is True
        updated_task = task_list.get_task(task.id)
        assert updated_task.title == "New title"

    def test_update_task_description(self):
        """Test updating task description."""
        task_list = TaskList()
        task = task_list.add_task("Test task", "Old description")

        success = task_list.update_task(task.id, description="New description")

        assert success is True
        updated_task = task_list.get_task(task.id)
        assert updated_task.description == "New description"

    def test_update_task_status(self):
        """Test updating task status."""
        task_list = TaskList()
        task = task_list.add_task("Test task")

        success = task_list.update_task(task.id, status="completed")

        assert success is True
        updated_task = task_list.get_task(task.id)
        assert updated_task.status == "completed"

    def test_update_task_multiple_fields(self):
        """Test updating multiple fields of a task."""
        task_list = TaskList()
        task = task_list.add_task("Old title", "Old description")

        success = task_list.update_task(
            task.id,
            title="New title",
            description="New description",
            status="completed"
        )

        assert success is True
        updated_task = task_list.get_task(task.id)
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"
        assert updated_task.status == "completed"

    def test_update_nonexistent_task(self):
        """Test updating a non-existent task."""
        task_list = TaskList()

        success = task_list.update_task(999, title="New title")

        assert success is False

    def test_delete_task_exists(self):
        """Test deleting an existing task."""
        task_list = TaskList()
        task = task_list.add_task("Test task")

        success = task_list.delete_task(task.id)

        assert success is True
        assert task_list.get_task(task.id) is None
        assert len(task_list.list_tasks()) == 0

    def test_delete_task_not_exists(self):
        """Test deleting a non-existent task."""
        task_list = TaskList()

        success = task_list.delete_task(999)

        assert success is False

    def test_list_tasks(self):
        """Test listing all tasks."""
        task_list = TaskList()
        task1 = task_list.add_task("Task 1")
        task2 = task_list.add_task("Task 2")

        tasks = task_list.list_tasks()

        assert len(tasks) == 2
        assert task1 in tasks
        assert task2 in tasks

    def test_complete_task(self):
        """Test marking a task as complete."""
        task_list = TaskList()
        task = task_list.add_task("Test task")

        success = task_list.complete_task(task.id)

        assert success is True
        completed_task = task_list.get_task(task.id)
        assert completed_task.status == "completed"

    def test_incomplete_task(self):
        """Test marking a task as incomplete."""
        task_list = TaskList()
        task = task_list.add_task("Test task")
        task_list.complete_task(task.id)  # First mark as complete

        success = task_list.incomplete_task(task.id)

        assert success is True
        incomplete_task = task_list.get_task(task.id)
        assert incomplete_task.status == "pending"

    def test_incrementing_ids(self):
        """Test that task IDs increment correctly."""
        task_list = TaskList()
        task1 = task_list.add_task("Task 1")
        task2 = task_list.add_task("Task 2")
        task3 = task_list.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        assert task_list.get_next_id() == 4