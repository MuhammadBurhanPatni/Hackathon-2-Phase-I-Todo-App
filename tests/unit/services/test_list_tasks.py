"""
Unit tests for the list_tasks functionality in TaskService.
"""
import pytest
from todo_app.services.task_service import TaskService


class TestListTasks:
    def test_list_tasks_empty(self):
        """Test listing tasks when no tasks exist."""
        service = TaskService()
        tasks = service.list_tasks()

        assert len(tasks) == 0

    def test_list_tasks_single_task(self):
        """Test listing tasks when one task exists."""
        service = TaskService()
        added_task = service.add_task("Test task")

        tasks = service.list_tasks()

        assert len(tasks) == 1
        assert tasks[0].id == added_task.id
        assert tasks[0].title == added_task.title

    def test_list_tasks_multiple_tasks(self):
        """Test listing tasks when multiple tasks exist."""
        service = TaskService()
        task1 = service.add_task("Task 1")
        task2 = service.add_task("Task 2", "Description 2")
        task3 = service.add_task("Task 3")

        tasks = service.list_tasks()

        assert len(tasks) == 3
        # Check that all tasks are present
        task_ids = [task.id for task in tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id in task_ids

        # Check that titles match
        task_titles = [task.title for task in tasks]
        assert "Task 1" in task_titles
        assert "Task 2" in task_titles
        assert "Task 3" in task_titles

    def test_list_tasks_after_operations(self):
        """Test that list_tasks reflects changes after add, update, delete operations."""
        service = TaskService()
        # Add some tasks
        task1 = service.add_task("Initial task 1")
        task2 = service.add_task("Initial task 2")

        # List initial tasks
        initial_tasks = service.list_tasks()
        assert len(initial_tasks) == 2

        # Add another task
        task3 = service.add_task("New task")
        tasks_after_add = service.list_tasks()
        assert len(tasks_after_add) == 3

        # Update a task
        service.update_task(task1.id, title="Updated task 1")
        tasks_after_update = service.list_tasks()
        assert len(tasks_after_update) == 3

        # Verify the update is reflected
        updated_task = next((t for t in tasks_after_update if t.id == task1.id), None)
        assert updated_task is not None
        assert updated_task.title == "Updated task 1"

        # Delete a task
        service.delete_task(task2.id)
        tasks_after_delete = service.list_tasks()
        assert len(tasks_after_delete) == 2

        # Verify the deleted task is not in the list
        remaining_ids = [task.id for task in tasks_after_delete]
        assert task2.id not in remaining_ids
        assert task1.id in remaining_ids
        assert task3.id in remaining_ids

    def test_list_tasks_returns_copy_not_reference(self):
        """Test that list_tasks returns a copy, not a reference to internal storage."""
        service = TaskService()
        service.add_task("Task 1")
        service.add_task("Task 2")

        tasks_list1 = service.list_tasks()
        tasks_list2 = service.list_tasks()

        # The lists should be separate objects
        assert tasks_list1 is not tasks_list2

        # Modifying one shouldn't affect the other (though we can't actually modify the list structure)
        # We can verify they have the same content
        assert len(tasks_list1) == len(tasks_list2)
        for t1, t2 in zip(tasks_list1, tasks_list2):
            assert t1.id == t2.id
            assert t1.title == t2.title

    def test_list_tasks_preserves_task_attributes(self):
        """Test that list_tasks preserves all task attributes."""
        service = TaskService()
        original_task = service.add_task("Test title", "Test description")
        service.complete_task(original_task.id)  # Change status to completed

        tasks = service.list_tasks()
        listed_task = tasks[0]

        # Verify all attributes are preserved
        assert listed_task.id == original_task.id
        assert listed_task.title == original_task.title
        assert listed_task.description == original_task.description
        assert listed_task.status == "completed"  # Status should be updated