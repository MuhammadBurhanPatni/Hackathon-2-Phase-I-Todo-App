"""
Unit tests for the Task model.
"""
import pytest
from datetime import datetime
from todo_app.models.task import Task


class TestTask:
    def test_task_creation(self):
        """Test creating a Task object with required parameters."""
        task = Task(task_id=1, title="Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == ""
        assert task.status == "pending"
        assert isinstance(task.created_at, datetime)

    def test_task_creation_with_all_params(self):
        """Test creating a Task object with all parameters."""
        created_at = datetime.now()
        task = Task(
            task_id=1,
            title="Test task",
            description="Test description",
            status="completed",
            created_at=created_at
        )

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.status == "completed"
        assert task.created_at == created_at

    def test_task_default_status(self):
        """Test that Task has default status of 'pending'."""
        task = Task(task_id=1, title="Test task")

        assert task.status == "pending"

    def test_task_default_description(self):
        """Test that Task has default empty description."""
        task = Task(task_id=1, title="Test task")

        assert task.description == ""

    def test_task_repr(self):
        """Test the string representation of a Task."""
        task = Task(task_id=1, title="Test task", status="pending")
        repr_str = repr(task)

        assert "Task(id=1, title='Test task', status='pending'" in repr_str

    def test_task_equality(self):
        """Test equality comparison between Task objects."""
        task1 = Task(task_id=1, title="Test task", description="Desc", status="pending")
        task2 = Task(task_id=1, title="Test task", description="Desc", status="pending")
        task3 = Task(task_id=2, title="Test task", description="Desc", status="pending")

        assert task1 == task2
        assert task1 != task3

    def test_to_dict(self):
        """Test converting Task to dictionary."""
        created_at = datetime(2023, 1, 1, 12, 0, 0)
        task = Task(
            task_id=1,
            title="Test task",
            description="Test description",
            status="completed",
            created_at=created_at
        )

        task_dict = task.to_dict()

        assert task_dict["id"] == 1
        assert task_dict["title"] == "Test task"
        assert task_dict["description"] == "Test description"
        assert task_dict["status"] == "completed"
        assert task_dict["created_at"] == "2023-01-01T12:00:00"

    def test_from_dict(self):
        """Test creating Task from dictionary."""
        task_data = {
            "id": 1,
            "title": "Test task",
            "description": "Test description",
            "status": "completed",
            "created_at": "2023-01-01T12:00:00"
        }

        task = Task.from_dict(task_data)

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.status == "completed"
        assert task.created_at.year == 2023
        assert task.created_at.month == 1
        assert task.created_at.day == 1