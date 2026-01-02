"""
Acceptance scenario tests for the complete/incomplete commands based on the specification.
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


class TestCompleteAcceptanceScenarios:
    def test_acceptance_scenario_1_mark_incomplete_task_as_complete(self):
        """
        Acceptance Scenario 1:
        Given a task exists in the list with incomplete status, When user runs "todo complete 1",
        Then the task status changes to complete and is reflected when viewing the list
        """
        # Add a task first (it will have 'pending' status by default)
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Initially, the task should be pending
        list_result_before = run_todo_command(["list"])
        assert list_result_before.returncode == 0
        assert "pending" in list_result_before.stdout

        # Run the complete command
        complete_result = run_todo_command(["complete", str(task_id)])

        # Verify the command succeeded
        assert complete_result.returncode == 0
        assert f"Task {task_id} marked as complete" in complete_result.stdout

        # Verify the status change is reflected when viewing the list
        list_result_after = run_todo_command(["list"])
        assert list_result_after.returncode == 0
        assert "completed" in list_result_after.stdout

    def test_acceptance_scenario_2_mark_complete_task_as_incomplete(self):
        """
        Acceptance Scenario 2:
        Given a task exists in the list with complete status, When user runs "todo incomplete 1",
        Then the task status changes to incomplete and is reflected when viewing the list
        """
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Mark the task as complete first
        complete_result = run_todo_command(["complete", str(task_id)])
        assert complete_result.returncode == 0

        # Verify it's marked as complete
        list_result_before = run_todo_command(["list"])
        assert list_result_before.returncode == 0
        assert "completed" in list_result_before.stdout

        # Run the incomplete command
        incomplete_result = run_todo_command(["incomplete", str(task_id)])

        # Verify the command succeeded
        assert incomplete_result.returncode == 0
        assert f"Task {task_id} marked as incomplete" in incomplete_result.stdout

        # Verify the status change is reflected when viewing the list
        list_result_after = run_todo_command(["list"])
        assert list_result_after.returncode == 0
        assert "pending" in list_result_after.stdout  # 'pending' is the term used for incomplete tasks