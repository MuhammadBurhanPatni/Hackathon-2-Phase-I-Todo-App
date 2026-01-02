"""
Comprehensive test suite covering all functionality of the todo application.
Tests for T061: Create comprehensive test suite covering all functionality
"""
import pytest
from todo_app.services.task_service import TaskService
from todo_app.models.task import Task


class TestComprehensiveWorkflow:
    """Test comprehensive workflow covering all functionality."""

    def test_full_crud_workflow(self):
        """Test a complete workflow of all CRUD operations."""
        service = TaskService()

        # 1. Add tasks
        task1 = service.add_task("Buy groceries", "Milk, bread, eggs")
        task2 = service.add_task("Walk the dog")
        task3 = service.add_task("Write report", "Finish quarterly report")

        # Verify tasks were added
        tasks = service.list_tasks()
        assert len(tasks) == 3
        assert any(task.title == "Buy groceries" for task in tasks)
        assert any(task.title == "Walk the dog" for task in tasks)
        assert any(task.title == "Write report" for task in tasks)

        # 2. Update a task
        success = service.update_task(task1.id, "Buy groceries updated", "Milk, bread, eggs, cheese")
        assert success is True

        # Verify update worked
        updated_task = service.get_task(task1.id)
        assert updated_task.title == "Buy groceries updated"
        assert updated_task.description == "Milk, bread, eggs, cheese"

        # 3. Mark a task as complete
        success = service.complete_task(task2.id)
        assert success is True

        # Verify task is complete
        completed_task = service.get_task(task2.id)
        assert completed_task.status == "completed"

        # 4. Mark a task as incomplete
        success = service.incomplete_task(task1.id)  # Even though it was pending, this should work
        assert success is True

        # 5. List tasks to verify all operations
        tasks = service.list_tasks()
        assert len(tasks) == 3

        # Verify statuses
        completed_tasks = [t for t in tasks if t.status == "completed"]
        pending_tasks = [t for t in tasks if t.status == "pending"]
        assert len(completed_tasks) == 1
        assert len(pending_tasks) == 2

        # 6. Delete a task
        success = service.delete_task(task3.id)
        assert success is True

        # Verify task was deleted
        tasks = service.list_tasks()
        assert len(tasks) == 2

    def test_error_handling_comprehensive(self):
        """Test comprehensive error handling across all operations."""
        service = TaskService()

        # Add a valid task
        task = service.add_task("Valid task")

        # Test invalid ID operations
        with pytest.raises(Exception):  # This will be InvalidTaskIdError
            service.get_task(0)

        with pytest.raises(Exception):  # This will be InvalidTaskIdError
            service.complete_task(-1)

        with pytest.raises(Exception):  # This will be InvalidTaskIdError
            service.update_task("invalid", "new title")

        # Test operations on non-existent task IDs (should return False, not raise)
        assert service.get_task(999) is None
        assert service.complete_task(999) is False
        assert service.incomplete_task(999) is False
        assert service.update_task(999, "new title") is False
        assert service.delete_task(999) is False

        # Test invalid data
        with pytest.raises(Exception):  # This will be InvalidTaskDataError
            service.add_task("")  # Empty title

        with pytest.raises(Exception):  # This will be InvalidTaskDataError
            service.add_task("a" * 201)  # Title too long

        with pytest.raises(Exception):  # This will be InvalidTaskDataError
            service.add_task("valid title", "a" * 1001)  # Description too long

    def test_multiple_sessions_simulation(self):
        """Simulate multiple application sessions with cleanup."""
        # Session 1
        service1 = TaskService()
        for i in range(3):
            service1.add_task(f"Session 1 Task {i}")

        tasks1 = service1.list_tasks()
        assert len(tasks1) == 3

        # Simulate session 1 ending (cleanup)
        service1.clear_all_tasks()

        # Verify cleanup worked
        tasks1_after = service1.list_tasks()
        assert len(tasks1_after) == 0
        assert service1.get_next_id() == 1

        # Session 2
        service2 = TaskService()
        for i in range(2):
            service2.add_task(f"Session 2 Task {i}")

        tasks2 = service2.list_tasks()
        assert len(tasks2) == 2

        # Verify new session starts with ID 1
        all_tasks2 = service2.list_tasks()
        task_ids = [task.id for task in all_tasks2]
        assert set(task_ids) == {1, 2}

    def test_validation_comprehensive(self):
        """Test comprehensive validation across all operations."""
        service = TaskService()

        # Test valid inputs
        valid_task = service.add_task("Valid title", "Valid description")
        assert valid_task.title == "Valid title"
        assert valid_task.description == "Valid description"

        # Test title validation
        with pytest.raises(Exception):
            service.add_task("")  # Empty title
        with pytest.raises(Exception):
            service.add_task("   ")  # Whitespace only
        with pytest.raises(Exception):
            service.add_task("a" * 201)  # Too long

        # Test description validation
        with pytest.raises(Exception):
            service.add_task("Valid title", "a" * 1001)  # Too long description

        # Test update validation
        task = service.add_task("Original")
        with pytest.raises(Exception):
            service.update_task(task.id, "")  # Empty title update
        with pytest.raises(Exception):
            service.update_task(task.id, "a" * 201)  # Too long title update
        with pytest.raises(Exception):
            service.update_task(task.id, description="a" * 1001)  # Too long description update

    def test_performance_and_validation_combination(self):
        """Test performance requirements combined with validation."""
        import time

        service = TaskService()

        # Add multiple tasks and measure performance
        start_time = time.time()
        for i in range(10):
            service.add_task(f"Performance Task {i}", f"Description {i}")
        add_time = (time.time() - start_time) * 1000  # Convert to ms

        # Should be fast
        assert add_time < 1000, f"Adding 10 tasks took {add_time:.2f}ms, should be < 1000ms"

        # List tasks and measure performance
        start_time = time.time()
        tasks = service.list_tasks()
        list_time = (time.time() - start_time) * 1000  # Convert to ms

        # Should be fast
        assert list_time < 100, f"Listing tasks took {list_time:.2f}ms, should be < 100ms"
        assert len(tasks) == 10

        # Update tasks and measure performance
        start_time = time.time()
        for i in range(0, 10, 2):  # Update every other task
            service.update_task(i + 1, f"Updated Task {i}")
        update_time = (time.time() - start_time) * 1000  # Convert to ms

        # Should be fast
        assert update_time < 500, f"Updating 5 tasks took {update_time:.2f}ms, should be < 500ms"

    def test_concurrent_style_operations(self):
        """Test operations that might happen in a real usage scenario."""
        service = TaskService()

        # Add several tasks
        tasks = []
        for i in range(5):
            task = service.add_task(f"Task {i}", f"Description {i}")
            tasks.append(task)

        # Do various operations in a mixed order
        # Complete some tasks
        service.complete_task(tasks[0].id)
        service.complete_task(tasks[2].id)
        service.complete_task(tasks[4].id)

        # Update some tasks
        service.update_task(tasks[1].id, "Updated Task 1")
        service.update_task(tasks[3].id, description="Updated Description 3")

        # List all to verify state
        all_tasks = service.list_tasks()
        assert len(all_tasks) == 5

        # Verify statuses
        completed = [t for t in all_tasks if t.status == "completed"]
        pending = [t for t in all_tasks if t.status == "pending"]
        assert len(completed) == 3
        assert len(pending) == 2

        # Verify updates
        updated_task1 = next(t for t in all_tasks if t.id == tasks[1].id)
        assert updated_task1.title == "Updated Task 1"

        updated_task3 = next(t for t in all_tasks if t.id == tasks[3].id)
        assert updated_task3.description == "Updated Description 3"

        # Delete some tasks
        service.delete_task(tasks[1].id)
        service.delete_task(tasks[3].id)

        # Verify deletions
        final_tasks = service.list_tasks()
        assert len(final_tasks) == 3

        # Verify correct tasks were deleted
        final_ids = {t.id for t in final_tasks}
        expected_ids = {tasks[0].id, tasks[2].id, tasks[4].id}
        assert final_ids == expected_ids

    def test_edge_case_combinations(self):
        """Test edge case combinations."""
        service = TaskService()

        # Add one task
        task = service.add_task("Single task")

        # Immediately complete it
        success = service.complete_task(task.id)
        assert success is True

        # Immediately mark it incomplete
        success = service.incomplete_task(task.id)
        assert success is True

        # Update it
        success = service.update_task(task.id, "Updated single task")
        assert success is True

        # Verify the update worked
        updated_task = service.get_task(task.id)
        assert updated_task.title == "Updated single task"

        # Delete it
        success = service.delete_task(task.id)
        assert success is True

        # Verify it's gone
        assert service.get_task(task.id) is None

        # Add a new task - should get ID 1
        new_task = service.add_task("New task after deletion")
        assert new_task.id == 1


class TestIntegrationScenarios:
    """Test integration scenarios that combine multiple features."""

    def test_realistic_user_workflow(self):
        """Test a realistic user workflow."""
        service = TaskService()

        # User starts their day
        # Add some tasks
        work_task = service.add_task("Prepare presentation", "Get slides ready for meeting")
        personal_task = service.add_task("Buy groceries", "Milk, bread, eggs, cheese")
        exercise_task = service.add_task("Go for a run")

        # Check what they have to do
        tasks = service.list_tasks()
        assert len(tasks) == 3

        # Work on tasks during the day
        # Complete the exercise
        service.complete_task(exercise_task.id)

        # Update the work task as it evolves
        service.update_task(work_task.id, "Prepare presentation", "Get slides ready for 3pm meeting")

        # Add a new urgent task
        urgent_task = service.add_task("Fix critical bug", "System is down")

        # At the end of the day, review completed tasks
        all_tasks = service.list_tasks()
        completed = [t for t in all_tasks if t.status == "completed"]
        pending = [t for t in all_tasks if t.status == "pending"]

        assert len(completed) == 1  # exercise task
        assert len(pending) == 3   # work task, personal task, urgent task

        # Complete the work task
        service.complete_task(work_task.id)

        # End of day - clear completed tasks if needed
        # (In our app, we keep them until explicitly deleted)
        remaining_tasks = service.list_tasks()
        completed_now = [t for t in remaining_tasks if t.status == "completed"]
        assert len(completed_now) == 2  # exercise and work tasks

    def test_validation_and_error_recovery(self):
        """Test validation with error recovery."""
        service = TaskService()

        # Try to add invalid tasks (should fail)
        invalid_attempts = [
            ("", None),  # Empty title
            ("a" * 201, "valid desc"),  # Title too long
            ("valid", "a" * 1001),  # Desc too long
        ]

        for title, desc in invalid_attempts:
            with pytest.raises(Exception):
                if desc is not None:
                    service.add_task(title, desc)
                else:
                    service.add_task(title)

        # Add valid tasks after failed attempts (should work)
        valid_task = service.add_task("Valid task after errors")
        assert valid_task.title == "Valid task after errors"

        # Verify the valid task exists
        tasks = service.list_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Valid task after errors"