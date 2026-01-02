"""
Unit tests for cleanup functionality on application exit.
Tests for T059: Implement proper cleanup on application exit (clear in-memory tasks)
"""
import pytest
from todo_app.services.task_service import TaskService


class TestCleanupFunctionality:
    """Test cleanup functionality for clearing in-memory tasks on exit."""

    def test_clear_all_tasks_method(self):
        """Test that the clear_all_tasks method works correctly."""
        service = TaskService()

        # Add some tasks
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2", "Description for task 2")
        task3 = service.add_task("Task 3")

        # Verify tasks exist
        tasks = service.list_tasks()
        assert len(tasks) == 3

        # Clear all tasks
        service.clear_all_tasks()

        # Verify no tasks remain
        tasks = service.list_tasks()
        assert len(tasks) == 0

        # Verify next ID is reset to 1
        next_id = service.get_next_id()
        assert next_id == 1

    def test_clear_all_tasks_with_completed_tasks(self):
        """Test clearing tasks that include completed ones."""
        service = TaskService()

        # Add and complete some tasks
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")
        task3 = service.add_task("Task 3")

        service.complete_task(task1.id)
        service.complete_task(task3.id)

        # Verify tasks exist with different statuses
        tasks = service.list_tasks()
        assert len(tasks) == 3
        assert any(task.status == "completed" for task in tasks)
        assert any(task.status == "pending" for task in tasks)

        # Clear all tasks
        service.clear_all_tasks()

        # Verify no tasks remain
        tasks = service.list_tasks()
        assert len(tasks) == 0

    def test_clear_all_tasks_then_add_new(self):
        """Test that after clearing, new tasks start with ID 1."""
        service = TaskService()

        # Add some tasks
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2")

        # Verify initial state
        tasks = service.list_tasks()
        assert len(tasks) == 2
        assert task1.id == 1
        assert task2.id == 2

        # Clear all tasks
        service.clear_all_tasks()

        # Add new tasks - they should start from ID 1 again
        new_task1 = service.add_task("New Task 1")
        new_task2 = service.add_task("New Task 2")

        # Verify new tasks start with ID 1
        assert new_task1.id == 1
        assert new_task2.id == 2

        # Verify only new tasks exist
        tasks = service.list_tasks()
        assert len(tasks) == 2
        assert tasks[0].title == "New Task 1"
        assert tasks[1].title == "New Task 2"

    def test_clear_all_tasks_multiple_times(self):
        """Test that clearing tasks multiple times works correctly."""
        service = TaskService()

        # Add tasks and clear multiple times
        for i in range(3):
            # Add some tasks
            service.add_task(f"Task {i}-1")
            service.add_task(f"Task {i}-2")

            # Verify tasks exist
            tasks = service.list_tasks()
            assert len(tasks) == 2

            # Clear all tasks
            service.clear_all_tasks()

            # Verify no tasks remain
            tasks = service.list_tasks()
            assert len(tasks) == 0

            # Verify next ID is reset
            next_id = service.get_next_id()
            assert next_id == 1

    def test_clear_all_tasks_on_empty_service(self):
        """Test that clearing an empty service works correctly."""
        service = TaskService()

        # Verify service starts empty
        tasks = service.list_tasks()
        assert len(tasks) == 0

        # Clear should work even when empty
        service.clear_all_tasks()

        # Verify still empty
        tasks = service.list_tasks()
        assert len(tasks) == 0

        # Add a task after clearing empty service
        task = service.add_task("New task")
        assert task.id == 1


class TestIntegrationWithCLI:
    """Test integration of cleanup functionality with CLI."""

    def test_cli_cleanup_on_exit_simulation(self):
        """Simulate CLI cleanup functionality by testing the clear_all_tasks method."""
        service = TaskService()

        # Add tasks as if they were added during a CLI session
        for i in range(5):
            service.add_task(f"Session task {i}", f"Description {i}")

        # Verify tasks exist
        tasks = service.list_tasks()
        assert len(tasks) == 5

        # Simulate application exit by calling cleanup
        service.clear_all_tasks()

        # Verify all tasks are cleared
        tasks = service.list_tasks()
        assert len(tasks) == 0

        # Verify ID counter is reset for next session
        next_task = service.add_task("Next session task")
        assert next_task.id == 1