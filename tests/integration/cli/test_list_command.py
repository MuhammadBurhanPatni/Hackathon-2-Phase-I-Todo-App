"""
Integration tests for the list command in the CLI.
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


class TestListCommandIntegration:
    def test_list_empty_tasks(self):
        """Integration test: list command when no tasks exist."""
        result = run_todo_command(["list"])

        # Should succeed and show no tasks message
        assert result.returncode == 0
        assert "No tasks found" in result.stdout

    def test_list_single_task(self):
        """Integration test: list command with one task."""
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Then list tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "Test task" in list_result.stdout
        assert "pending" in list_result.stdout

    def test_list_multiple_tasks(self):
        """Integration test: list command with multiple tasks."""
        # Add multiple tasks
        add_result1 = run_todo_command(["add", "First task"])
        assert add_result1.returncode == 0

        add_result2 = run_todo_command(["add", "Second task", "-d", "Second description"])
        assert add_result2.returncode == 0

        # List tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "First task" in list_result.stdout
        assert "Second task" in list_result.stdout
        assert "Second description" in list_result.stdout

    def test_list_with_completed_tasks(self):
        """Integration test: list command showing completed tasks."""
        # Add a task
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Get the task ID from the output (format: "Task added successfully with ID: X")
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Complete the task
        complete_result = run_todo_command(["complete", str(task_id)])
        assert complete_result.returncode == 0

        # List tasks and verify it shows as completed
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "completed" in list_result.stdout

    def test_list_after_task_operations(self):
        """Integration test: list command after various operations."""
        # Add tasks
        add_result1 = run_todo_command(["add", "Task 1"])
        assert add_result1.returncode == 0

        add_result2 = run_todo_command(["add", "Task 2"])
        assert add_result2.returncode == 0

        # Get the task ID for the second task
        import re
        match = re.search(r"ID: (\d+)", add_result2.stdout)
        assert match, "Could not extract task ID from add result"
        task_id2 = int(match.group(1))

        # Update the second task
        update_result = run_todo_command(["update", str(task_id2), "--title", "Updated Task 2"])
        assert update_result.returncode == 0

        # Complete the first task
        match = re.search(r"ID: (\d+)", add_result1.stdout)
        assert match, "Could not extract task ID from add result"
        task_id1 = int(match.group(1))

        complete_result = run_todo_command(["complete", str(task_id1)])
        assert complete_result.returncode == 0

        # List tasks and verify all changes are reflected
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "Task 1" in list_result.stdout
        assert "Updated Task 2" in list_result.stdout
        assert "completed" in list_result.stdout  # Task 1 should be completed
        assert "pending" in list_result.stdout   # Task 2 should be pending

    def test_list_formatting(self):
        """Integration test: verify list command output formatting."""
        # Add a task
        add_result = run_todo_command(["add", "Format test task", "-d", "Format test description"])
        assert add_result.returncode == 0

        # List tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0

        # Check for header
        assert "ID" in list_result.stdout
        assert "Status" in list_result.stdout
        assert "Title" in list_result.stdout
        assert "Description" in list_result.stdout

        # Check for separator line
        assert "-" in list_result.stdout

    def test_list_task_with_long_title_and_description(self):
        """Integration test: list command with long title and description."""
        long_title = "A" * 50  # Make it long enough to potentially be truncated
        long_description = "B" * 50  # Make it long enough to potentially be truncated

        # Add a task with long title and description
        add_result = run_todo_command(["add", long_title, "-d", long_description])
        assert add_result.returncode == 0

        # List tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert long_title[:30] in list_result.stdout  # Check for the title (potentially truncated)
        assert long_description[:30] in list_result.stdout  # Check for the description (potentially truncated)