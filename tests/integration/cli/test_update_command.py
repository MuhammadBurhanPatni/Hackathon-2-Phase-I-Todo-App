"""
Integration tests for the update command in the CLI.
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


class TestUpdateCommandIntegration:
    def test_update_task_title_success(self):
        """Integration test: update task title successfully."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title", "-d", "Old description"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Update the task title
        update_result = run_todo_command(["update", str(task_id), "--title", "New title"])
        assert update_result.returncode == 0
        assert f"Task {task_id} updated successfully" in update_result.stdout

        # Verify the update by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "New title" in list_result.stdout
        assert "Old description" in list_result.stdout  # Description should remain unchanged

    def test_update_task_description_success(self):
        """Integration test: update task description successfully."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title", "-d", "Old description"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Update the task description
        update_result = run_todo_command(["update", str(task_id), "--description", "New description"])
        assert update_result.returncode == 0
        assert f"Task {task_id} updated successfully" in update_result.stdout

        # Verify the update by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "Old title" in list_result.stdout  # Title should remain unchanged
        assert "New description" in list_result.stdout

    def test_update_task_both_fields_success(self):
        """Integration test: update both title and description successfully."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title", "-d", "Old description"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Update both title and description
        update_result = run_todo_command([
            "update", str(task_id),
            "--title", "New title",
            "--description", "New description"
        ])
        assert update_result.returncode == 0
        assert f"Task {task_id} updated successfully" in update_result.stdout

        # Verify the update by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "New title" in list_result.stdout
        assert "New description" in list_result.stdout

    def test_update_task_not_found(self):
        """Integration test: try to update a non-existent task."""
        result = run_todo_command(["update", "999", "--title", "New title"])

        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

    def test_update_task_invalid_id(self):
        """Integration test: try to update a task with invalid ID."""
        result = run_todo_command(["update", "-1", "--title", "New title"])

        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

    def test_update_task_no_changes_specified(self):
        """Integration test: try to update a task without specifying title or description."""
        # Add a task first
        add_result = run_todo_command(["add", "Test title", "-d", "Test description"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Try to update without specifying title or description
        update_result = run_todo_command(["update", str(task_id)])
        assert update_result.returncode == 1  # Error due to missing required fields
        assert "at least one of --title or --description must be provided" in update_result.stderr.lower()

    def test_update_task_invalid_title_empty(self):
        """Integration test: try to update a task with empty title."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Try to update with empty title
        update_result = run_todo_command(["update", str(task_id), "--title", ""])
        assert update_result.returncode == 1  # Validation error
        assert "error:" in update_result.stderr.lower()

    def test_update_task_invalid_title_too_long(self):
        """Integration test: try to update a task with title that's too long."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Try to update with very long title
        long_title = "a" * 201
        update_result = run_todo_command(["update", str(task_id), "--title", long_title])
        assert update_result.returncode == 1  # Validation error
        assert "error:" in update_result.stderr.lower()

    def test_update_task_invalid_description_too_long(self):
        """Integration test: try to update a task with description that's too long."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Try to update with very long description
        long_description = "a" * 1001
        update_result = run_todo_command(["update", str(task_id), "--description", long_description])
        assert update_result.returncode == 1  # Validation error
        assert "error:" in update_result.stderr.lower()

    def test_update_task_special_characters(self):
        """Integration test: update task with special characters."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Update with special characters
        special_title = "New title with special chars: !@#$%^&*()"
        special_description = "New description with special chars: []{}|;:<>?/"
        update_result = run_todo_command([
            "update", str(task_id),
            "--title", special_title,
            "--description", special_description
        ])
        assert update_result.returncode == 0
        assert f"Task {task_id} updated successfully" in update_result.stdout

        # Verify the update by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "special chars:" in list_result.stdout

    def test_update_task_unicode_characters(self):
        """Integration test: update task with unicode characters."""
        # Add a task first
        add_result = run_todo_command(["add", "Old title"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Update with unicode characters
        unicode_title = "New title with unicode: café 🌟"
        unicode_description = "New description with unicode: résumé 📝"
        update_result = run_todo_command([
            "update", str(task_id),
            "--title", unicode_title,
            "--description", unicode_description
        ])
        assert update_result.returncode == 0
        assert f"Task {task_id} updated successfully" in update_result.stdout

        # Verify the update by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "café" in list_result.stdout

    def test_multiple_updates_to_same_task(self):
        """Integration test: perform multiple updates to the same task."""
        # Add a task first
        add_result = run_todo_command(["add", "Initial title", "-d", "Initial description"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # First update: change title
        update1_result = run_todo_command(["update", str(task_id), "--title", "Updated title 1"])
        assert update1_result.returncode == 0

        # Second update: change description
        update2_result = run_todo_command(["update", str(task_id), "--description", "Updated description 1"])
        assert update2_result.returncode == 0

        # Third update: change both
        update3_result = run_todo_command([
            "update", str(task_id),
            "--title", "Final title",
            "--description", "Final description"
        ])
        assert update3_result.returncode == 0

        # Verify final state by listing tasks
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "Final title" in list_result.stdout
        assert "Final description" in list_result.stdout