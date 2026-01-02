"""
Acceptance scenario tests for the update command based on the specification.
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


class TestUpdateAcceptanceScenarios:
    def test_acceptance_scenario_1_update_task_title(self):
        """
        Acceptance Scenario 1:
        Given a task exists in the list, When user runs "todo update 1 --title 'Updated title'",
        Then the task title is updated while other details remain unchanged
        """
        # Add a task first with a specific title and description
        add_result = run_todo_command(["add", "Original title", "-d", "Original description"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Initially verify the original values
        list_result_before = run_todo_command(["list"])
        assert "Original title" in list_result_before.stdout
        assert "Original description" in list_result_before.stdout

        # Run the update command to change the title
        update_result = run_todo_command(["update", str(task_id), "--title", "Updated title"])

        # Verify the command succeeded
        assert update_result.returncode == 0
        assert f"Task {task_id} updated successfully" in update_result.stdout

        # Verify the task title was updated while other details remain unchanged
        list_result_after = run_todo_command(["list"])
        assert list_result_after.returncode == 0
        assert "Updated title" in list_result_after.stdout  # Title should be updated
        assert "Original description" in list_result_after.stdout  # Description should remain unchanged

    def test_acceptance_scenario_2_update_task_description(self):
        """
        Acceptance Scenario 2:
        Given a task exists in the list, When user runs "todo update 1 --description 'Updated description'",
        Then the task description is updated while other details remain unchanged
        """
        # Add a task first with a specific title and description
        add_result = run_todo_command(["add", "Original title", "-d", "Original description"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Initially verify the original values
        list_result_before = run_todo_command(["list"])
        assert "Original title" in list_result_before.stdout
        assert "Original description" in list_result_before.stdout

        # Run the update command to change the description
        update_result = run_todo_command(["update", str(task_id), "--description", "Updated description"])

        # Verify the command succeeded
        assert update_result.returncode == 0
        assert f"Task {task_id} updated successfully" in update_result.stdout

        # Verify the task description was updated while other details remain unchanged
        list_result_after = run_todo_command(["list"])
        assert list_result_after.returncode == 0
        assert "Original title" in list_result_after.stdout  # Title should remain unchanged
        assert "Updated description" in list_result_after.stdout  # Description should be updated