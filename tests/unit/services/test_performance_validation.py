"""
Performance validation tests for the todo application.
Tests for T060: Add performance validation to ensure <100ms response times
"""
import time
import pytest
from todo_app.services.task_service import TaskService
from todo_app.models.task import Task


class TestPerformanceValidation:
    """Test performance validation for <100ms response times."""

    def test_add_task_performance(self):
        """Test that adding a task completes in under 100ms."""
        service = TaskService()

        start_time = time.time()
        task = service.add_task("Performance test task")
        end_time = time.time()

        duration_ms = (end_time - start_time) * 1000
        assert duration_ms < 100, f"Task addition took {duration_ms:.2f}ms, expected < 100ms"
        assert isinstance(task, Task)
        assert task.title == "Performance test task"

    def test_list_tasks_performance(self):
        """Test that listing tasks completes in under 100ms."""
        service = TaskService()

        # Add multiple tasks to test with a larger dataset
        for i in range(50):
            service.add_task(f"Task {i}", f"Description {i}")

        start_time = time.time()
        tasks = service.list_tasks()
        end_time = time.time()

        duration_ms = (end_time - start_time) * 1000
        assert duration_ms < 100, f"Task listing took {duration_ms:.2f}ms, expected < 100ms"
        assert len(tasks) == 50

    def test_complete_task_performance(self):
        """Test that completing a task completes in under 100ms."""
        service = TaskService()
        task = service.add_task("Test task")

        start_time = time.time()
        success = service.complete_task(task.id)
        end_time = time.time()

        duration_ms = (end_time - start_time) * 1000
        assert duration_ms < 100, f"Task completion took {duration_ms:.2f}ms, expected < 100ms"
        assert success is True

    def test_update_task_performance(self):
        """Test that updating a task completes in under 100ms."""
        service = TaskService()
        task = service.add_task("Original title", "Original description")

        start_time = time.time()
        success = service.update_task(task.id, "Updated title", "Updated description")
        end_time = time.time()

        duration_ms = (end_time - start_time) * 1000
        assert duration_ms < 100, f"Task update took {duration_ms:.2f}ms, expected < 100ms"
        assert success is True

    def test_delete_task_performance(self):
        """Test that deleting a task completes in under 100ms."""
        service = TaskService()
        task = service.add_task("Test task to delete")

        start_time = time.time()
        success = service.delete_task(task.id)
        end_time = time.time()

        duration_ms = (end_time - start_time) * 1000
        assert duration_ms < 100, f"Task deletion took {duration_ms:.2f}ms, expected < 100ms"
        assert success is True

    def test_multiple_operations_performance(self):
        """Test that multiple operations complete in reasonable time."""
        service = TaskService()

        # Add tasks
        start_time = time.time()
        for i in range(20):
            service.add_task(f"Task {i}")
        add_duration = (time.time() - start_time) * 1000

        # List tasks
        start_time = time.time()
        tasks = service.list_tasks()
        list_duration = (time.time() - start_time) * 1000

        # Update some tasks
        start_time = time.time()
        for i in range(0, 20, 2):  # Update every other task
            service.update_task(i + 1, f"Updated Task {i}")
        update_duration = (time.time() - start_time) * 1000

        # Complete some tasks
        start_time = time.time()
        for i in range(1, 20, 2):  # Complete every other task
            service.complete_task(i + 1)
        complete_duration = (time.time() - start_time) * 1000

        # Verify durations
        assert add_duration < 2000, f"Adding 20 tasks took {add_duration:.2f}ms, expected < 2000ms"
        assert list_duration < 100, f"Listing tasks took {list_duration:.2f}ms, expected < 100ms"
        assert update_duration < 1000, f"Updating 10 tasks took {update_duration:.2f}ms, expected < 1000ms"
        assert complete_duration < 1000, f"Completing 10 tasks took {complete_duration:.2f}ms, expected < 1000ms"

    def test_get_task_performance(self):
        """Test that getting a single task completes in under 100ms."""
        service = TaskService()
        task = service.add_task("Test task")

        start_time = time.time()
        retrieved_task = service.get_task(task.id)
        end_time = time.time()

        duration_ms = (end_time - start_time) * 1000
        assert duration_ms < 100, f"Task retrieval took {duration_ms:.2f}ms, expected < 100ms"
        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title

    def test_incomplete_task_performance(self):
        """Test that marking a task as incomplete completes in under 100ms."""
        service = TaskService()
        task = service.add_task("Test task")
        service.complete_task(task.id)  # First complete it

        start_time = time.time()
        success = service.incomplete_task(task.id)
        end_time = time.time()

        duration_ms = (end_time - start_time) * 1000
        assert duration_ms < 100, f"Task incomplete operation took {duration_ms:.2f}ms, expected < 100ms"
        assert success is True