"""
Acceptance scenario tests for the list command based on the specification.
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


class TestListAcceptanceScenarios:
    def test_acceptance_scenario_1_list_tasks_with_data(self):
        """
        Acceptance Scenario 1:
        Given the application has tasks in the list, When user runs "todo list",
        Then all tasks are displayed with their ID, title, completion status, and description if present
        """
        # Add tasks to the application
        add_result1 = run_todo_command(["add", "Task 1", "-d", "Description 1"])
        assert add_result1.returncode == 0

        add_result2 = run_todo_command(["add", "Task 2"])
        assert add_result2.returncode == 0

        # Mark one task as complete
        import re
        match = re.search(r"ID: (\d+)", add_result1.stdout)
        assert match, "Could not extract task ID from add result"
        task_id1 = int(match.group(1))

        complete_result = run_todo_command(["complete", str(task_id1)])
        assert complete_result.returncode == 0

        # Run the list command
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0

        # Verify all tasks are displayed with their ID, title, completion status, and description
        assert "Task 1" in list_result.stdout  # Title
        assert "Task 2" in list_result.stdout  # Title
        assert "completed" in list_result.stdout  # Status for first task
        assert "pending" in list_result.stdout    # Status for second task
        assert "Description 1" in list_result.stdout  # Description for first task

        # Verify that IDs are present in the output
        assert str(task_id1) in list_result.stdout

        # Verify the format includes all required columns
        assert "ID" in list_result.stdout
        assert "Status" in list_result.stdout
        assert "Title" in list_result.stdout
        assert "Description" in list_result.stdout

    def test_acceptance_scenario_2_list_tasks_when_empty(self):
        """
        Acceptance Scenario 2:
        Given the application has no tasks in the list, When user runs "todo list",
        Then a message indicates there are no tasks to display
        """
        # Run the list command when no tasks exist
        list_result = run_todo_command(["list"])

        # Verify the command succeeded
        assert list_result.returncode == 0

        # Verify the appropriate message is displayed
        assert "No tasks found" in list_result.stdout