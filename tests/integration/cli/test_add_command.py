"""
Integration tests for the add command in the CLI.
"""
import subprocess
import sys
import os
from pathlib import Path


def run_todo_command(args):
    """Helper function to run the todo CLI command."""
    # Run the installed todo command
    cmd = ["todo"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result


class TestAddCommandIntegration:
    def test_add_task_title_only(self):
        """Integration test: add task with title only."""
        result = run_todo_command(["add", "Test task"])

        # Should succeed
        assert result.returncode == 0
        assert "Task added successfully with ID:" in result.stdout

    def test_add_task_with_description(self):
        """Integration test: add task with title and description."""
        result = run_todo_command(["add", "Test task", "-d", "Test description"])

        # Should succeed
        assert result.returncode == 0
        assert "Task added successfully with ID:" in result.stdout

    def test_add_task_empty_title_fails(self):
        """Integration test: adding task with empty title should fail."""
        result = run_todo_command(["add", ""])

        # Should fail with validation error
        assert result.returncode != 0
        assert "Error:" in result.stderr or "Error:" in result.stdout

    def test_add_task_whitespace_title_fails(self):
        """Integration test: adding task with whitespace-only title should fail."""
        result = run_todo_command(["add", "   "])

        # Should fail with validation error
        assert result.returncode != 0
        assert "Error:" in result.stderr or "Error:" in result.stdout

    def test_add_multiple_tasks(self):
        """Integration test: adding multiple tasks should work."""
        # Add first task
        result1 = run_todo_command(["add", "First task"])
        assert result1.returncode == 0
        assert "Task added successfully with ID: 1" in result1.stdout

        # Add second task
        result2 = run_todo_command(["add", "Second task"])
        assert result2.returncode == 0
        assert "Task added successfully with ID: 2" in result2.stdout

    def test_add_task_then_list(self):
        """Integration test: add task then list to verify it's stored."""
        # Add a task
        add_result = run_todo_command(["add", "Integration test task"])
        assert add_result.returncode == 0

        # List tasks to verify it was added
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "Integration test task" in list_result.stdout
        assert "pending" in list_result.stdout

    def test_add_task_with_special_characters(self):
        """Integration test: add task with special characters."""
        result = run_todo_command(["add", "Test task with special chars: !@#$%^&*()"])

        assert result.returncode == 0
        assert "Task added successfully with ID:" in result.stdout

    def test_add_task_with_unicode(self):
        """Integration test: add task with unicode characters."""
        result = run_todo_command(["add", "Task with unicode: café 🌟"])

        assert result.returncode == 0
        assert "Task added successfully with ID:" in result.stdout