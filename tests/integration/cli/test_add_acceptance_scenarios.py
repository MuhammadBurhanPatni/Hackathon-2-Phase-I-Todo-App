"""
Acceptance scenario tests for the add command based on the specification.
Tests the exact scenarios described in the user story.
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


class TestAddAcceptanceScenarios:
    def test_acceptance_scenario_1_add_task_with_title_only(self):
        """
        Acceptance Scenario 1:
        Given the application is running, When user runs "todo add 'Buy groceries'",
        Then a new task with title "Buy groceries" is added to the list with a unique ID and status of incomplete
        """
        # Run the add command
        result = run_todo_command(["add", "Buy groceries"])

        # Verify the command succeeded
        assert result.returncode == 0

        # Verify the success message
        assert "Task added successfully with ID:" in result.stdout

        # Verify the task appears in the list with correct details
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "Buy groceries" in list_result.stdout
        assert "pending" in list_result.stdout  # Should have status of incomplete/pending

    def test_acceptance_scenario_2_add_task_with_title_and_description(self):
        """
        Acceptance Scenario 2:
        Given the application is running, When user runs "todo add 'Buy groceries' -d 'Milk, bread, eggs'",
        Then a new task with title "Buy groceries" and description "Milk, bread, eggs" is added to the list with a unique ID and status of incomplete
        """
        # Run the add command with description
        result = run_todo_command(["add", "Buy groceries", "-d", "Milk, bread, eggs"])

        # Verify the command succeeded
        assert result.returncode == 0

        # Verify the success message
        assert "Task added successfully with ID:" in result.stdout

        # Verify the task appears in the list with correct details
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "Buy groceries" in list_result.stdout
        assert "Milk, bread, eggs" in list_result.stdout
        assert "pending" in list_result.stdout  # Should have status of incomplete/pending