"""
Integration tests for help functionality in CLI commands.
Tests for T057: Test help functionality for all commands
"""
import subprocess
import sys
from pathlib import Path


def run_todo_command(args):
    """Helper function to run the todo CLI command."""
    # Run the installed todo command using the module approach
    cmd = ["todo"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result


class TestHelpFunctionality:
    def test_main_help(self):
        """Test the main help functionality."""
        result = run_todo_command(["--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert "todo" in result.stdout.lower()
        assert "command-line todo application" in result.stdout.lower()
        assert "add" in result.stdout.lower()
        assert "list" in result.stdout.lower()
        assert "complete" in result.stdout.lower()
        assert "incomplete" in result.stdout.lower()
        assert "update" in result.stdout.lower()
        assert "delete" in result.stdout.lower()
        assert "examples:" in result.stdout.lower()
        assert "all tasks exist only in memory" in result.stdout.lower()

    def test_add_help(self):
        """Test the add command help functionality."""
        result = run_todo_command(["add", "--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert "add" in result.stdout.lower()
        assert "task title" in result.stdout.lower()
        assert "1-200 characters" in result.stdout.lower()
        assert "description" in result.stdout.lower()
        assert "0-1000 characters" in result.stdout.lower()

    def test_list_help(self):
        """Test the list command help functionality."""
        result = run_todo_command(["list", "--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert "list" in result.stdout.lower()
        assert "display all tasks" in result.stdout.lower()

    def test_complete_help(self):
        """Test the complete command help functionality."""
        result = run_todo_command(["complete", "--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert "complete" in result.stdout.lower()
        assert "mark a task as complete" in result.stdout.lower()
        assert "task id" in result.stdout.lower()

    def test_incomplete_help(self):
        """Test the incomplete command help functionality."""
        result = run_todo_command(["incomplete", "--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert "incomplete" in result.stdout.lower()
        assert "mark a task as incomplete" in result.stdout.lower()
        assert "task id" in result.stdout.lower()

    def test_update_help(self):
        """Test the update command help functionality."""
        result = run_todo_command(["update", "--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert "update" in result.stdout.lower()
        assert "update a task" in result.stdout.lower()
        assert "task id" in result.stdout.lower()
        assert "new task title" in result.stdout.lower()
        assert "1-200 characters" in result.stdout.lower()
        assert "new task description" in result.stdout.lower()
        assert "0-1000 characters" in result.stdout.lower()

    def test_delete_help(self):
        """Test the delete command help functionality."""
        result = run_todo_command(["delete", "--help"])
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
        assert "delete" in result.stdout.lower()
        assert "delete a task" in result.stdout.lower()
        assert "task id" in result.stdout.lower()

    def test_help_with_no_command(self):
        """Test that running with no arguments shows help."""
        result = run_todo_command([])
        assert result.returncode == 0  # Help display is successful
        assert "usage:" in result.stdout.lower()
        assert "todo" in result.stdout.lower()
        assert "command-line todo application" in result.stdout.lower()

    def test_help_contains_examples(self):
        """Test that main help contains example usage."""
        result = run_todo_command(["--help"])
        assert result.returncode == 0
        assert "examples:" in result.stdout.lower()
        assert "todo add" in result.stdout.lower()
        assert "todo list" in result.stdout.lower()
        assert "todo complete" in result.stdout.lower()
        assert "todo delete" in result.stdout.lower()

    def test_help_contains_memory_note(self):
        """Test that main help contains the memory-only note."""
        result = run_todo_command(["--help"])
        assert result.returncode == 0
        assert "memory" in result.stdout.lower()
        assert "discarded" in result.stdout.lower()

    def test_help_contains_validation_info(self):
        """Test that help contains validation information."""
        result_add = run_todo_command(["add", "--help"])
        assert result_add.returncode == 0
        assert "1-200 characters" in result_add.stdout
        assert "0-1000 characters" in result_add.stdout

    def test_help_for_unknown_command_shows_error(self):
        """Test that help for unknown command shows appropriate error."""
        result = run_todo_command(["unknown", "--help"])
        assert result.returncode == 2  # argparse error for unknown command
        assert "error:" in result.stderr.lower() or "unrecognized" in result.stderr.lower()