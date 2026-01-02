"""
Integration tests for the complete and incomplete commands in the CLI.
"""
import subprocess
import sys
import os
from pathlib import Path


def run_todo_command(args):
    """Helper function to run the todo CLI command."""
    # Run the installed todo command using the module approach
    cmd = ["todo"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result


class TestCompleteIncompleteCommandsIntegration:
    def test_complete_task_success(self):
        """Integration test: complete a task successfully."""
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Complete the task
        complete_result = run_todo_command(["complete", str(task_id)])
        assert complete_result.returncode == 0
        assert f"Task {task_id} marked as complete" in complete_result.stdout

        # Verify the status changed by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "completed" in list_result.stdout

    def test_incomplete_task_success(self):
        """Integration test: mark a completed task as incomplete."""
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Complete the task first
        complete_result = run_todo_command(["complete", str(task_id)])
        assert complete_result.returncode == 0

        # Now mark it as incomplete
        incomplete_result = run_todo_command(["incomplete", str(task_id)])
        assert incomplete_result.returncode == 0
        assert f"Task {task_id} marked as incomplete" in incomplete_result.stdout

        # Verify the status changed by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "pending" in list_result.stdout

    def test_complete_task_not_found(self):
        """Integration test: try to complete a non-existent task."""
        result = run_todo_command(["complete", "999"])

        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

    def test_incomplete_task_not_found(self):
        """Integration test: try to mark a non-existent task as incomplete."""
        result = run_todo_command(["incomplete", "999"])

        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

    def test_complete_task_invalid_id(self):
        """Integration test: try to complete a task with invalid ID."""
        result = run_todo_command(["complete", "-1"])

        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

    def test_incomplete_task_invalid_id(self):
        """Integration test: try to mark a task with invalid ID as incomplete."""
        result = run_todo_command(["incomplete", "-1"])

        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

    def test_complete_task_already_completed(self):
        """Integration test: try to complete an already completed task."""
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Complete the task first
        complete_result1 = run_todo_command(["complete", str(task_id)])
        assert complete_result1.returncode == 0

        # Try to complete it again
        complete_result2 = run_todo_command(["complete", str(task_id)])
        assert complete_result2.returncode == 0  # Should still succeed
        assert f"Task {task_id} marked as complete" in complete_result2.stdout

    def test_incomplete_task_already_pending(self):
        """Integration test: try to mark an already pending task as incomplete."""
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Mark it as incomplete (it's already pending by default)
        incomplete_result = run_todo_command(["incomplete", str(task_id)])
        assert incomplete_result.returncode == 0
        assert f"Task {task_id} marked as incomplete" in incomplete_result.stdout

    def test_complete_incomplete_chaining(self):
        """Integration test: test complete/incomplete status changes in sequence."""
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Initially pending
        list_result = run_todo_command(["list"])
        assert "pending" in list_result.stdout

        # Mark as complete
        complete_result = run_todo_command(["complete", str(task_id)])
        assert complete_result.returncode == 0
        list_result = run_todo_command(["list"])
        assert "completed" in list_result.stdout

        # Mark as incomplete
        incomplete_result = run_todo_command(["incomplete", str(task_id)])
        assert incomplete_result.returncode == 0
        list_result = run_todo_command(["list"])
        assert "pending" in list_result.stdout

        # Mark as complete again
        complete_result = run_todo_command(["complete", str(task_id)])
        assert complete_result.returncode == 0
        list_result = run_todo_command(["list"])
        assert "completed" in list_result.stdout

    def test_multiple_tasks_complete_incomplete(self):
        """Integration test: test complete/incomplete with multiple tasks."""
        # Add multiple tasks
        add_result1 = run_todo_command(["add", "Task 1"])
        assert add_result1.returncode == 0

        add_result2 = run_todo_command(["add", "Task 2"])
        assert add_result2.returncode == 0

        add_result3 = run_todo_command(["add", "Task 3"])
        assert add_result3.returncode == 0

        # Extract task IDs
        import re
        match1 = re.search(r"ID: (\d+)", add_result1.stdout)
        match2 = re.search(r"ID: (\d+)", add_result2.stdout)
        match3 = re.search(r"ID: (\d+)", add_result3.stdout)
        assert match1 and match2 and match3, "Could not extract task IDs"
        id1, id2, id3 = int(match1.group(1)), int(match2.group(1)), int(match3.group(1))

        # Initially all pending
        list_result = run_todo_command(["list"])
        assert list_result.stdout.count("pending") >= 3

        # Complete only task 2
        complete_result = run_todo_command(["complete", str(id2)])
        assert complete_result.returncode == 0

        # Verify only task 2 is completed
        list_result = run_todo_command(["list"])
        assert "completed" in list_result.stdout
        # Should have 2 pending and 1 completed
        assert list_result.stdout.count("pending") >= 2
        assert list_result.stdout.count("completed") >= 1

        # Mark task 1 as complete
        complete_result = run_todo_command(["complete", str(id1)])
        assert complete_result.returncode == 0

        # Verify two tasks are completed
        list_result = run_todo_command(["list"])
        assert list_result.stdout.count("completed") >= 2
        assert list_result.stdout.count("pending") >= 1

        # Mark task 2 as incomplete
        incomplete_result = run_todo_command(["incomplete", str(id2)])
        assert incomplete_result.returncode == 0

        # Verify the status changes
        list_result = run_todo_command(["list"])
        assert list_result.stdout.count("completed") >= 1  # task 1
        assert list_result.stdout.count("pending") >= 2   # task 2 and task 3