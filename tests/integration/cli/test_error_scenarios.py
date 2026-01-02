"""
Integration tests for error scenarios and edge cases in CLI commands.
Tests for T051: Test error scenarios for all commands in integration tests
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


class TestErrorScenariosIntegration:
    def test_add_command_error_scenarios(self):
        """Test error scenarios for the add command."""
        # Test add with empty title
        result = run_todo_command(["add", ""])
        assert result.returncode == 1
        assert "error:" in result.stderr.lower()

        # Test add with whitespace-only title
        result = run_todo_command(["add", "   "])
        assert result.returncode == 1
        assert "error:" in result.stderr.lower()

        # Test add with title that's too long (201+ characters)
        long_title = "a" * 201
        result = run_todo_command(["add", long_title])
        assert result.returncode == 1
        assert "error:" in result.stderr.lower()

        # Test add with title containing control characters
        result = run_todo_command(["add", "title\x01with\x02control"])
        assert result.returncode == 1
        assert "error:" in result.stderr.lower()

    def test_list_command_error_scenarios(self):
        """Test error scenarios for the list command."""
        # The list command should work even when there are no tasks
        result = run_todo_command(["list"])
        assert result.returncode == 0
        assert "No tasks found" in result.stdout

    def test_complete_command_error_scenarios(self):
        """Test error scenarios for the complete command."""
        # Test complete with non-existent task ID
        result = run_todo_command(["complete", "999"])
        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

        # Test complete with invalid task ID (negative)
        result = run_todo_command(["complete", "-1"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test complete with invalid task ID (zero)
        result = run_todo_command(["complete", "0"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test complete with non-integer ID
        result = run_todo_command(["complete", "abc"])
        assert result.returncode == 2  # argparse will exit with code 2 for invalid type
        assert "invalid" in result.stderr.lower()

    def test_incomplete_command_error_scenarios(self):
        """Test error scenarios for the incomplete command."""
        # Test incomplete with non-existent task ID
        result = run_todo_command(["incomplete", "999"])
        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

        # Test incomplete with invalid task ID (negative)
        result = run_todo_command(["incomplete", "-1"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test incomplete with invalid task ID (zero)
        result = run_todo_command(["incomplete", "0"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test incomplete with non-integer ID
        result = run_todo_command(["incomplete", "abc"])
        assert result.returncode == 2  # argparse will exit with code 2 for invalid type
        assert "invalid" in result.stderr.lower()

    def test_update_command_error_scenarios(self):
        """Test error scenarios for the update command."""
        # Test update with non-existent task ID
        result = run_todo_command(["update", "999", "--title", "new title"])
        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

        # Test update with invalid task ID (negative)
        result = run_todo_command(["update", "-1", "--title", "new title"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test update with invalid task ID (zero)
        result = run_todo_command(["update", "0", "--title", "new title"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test update with non-integer ID
        result = run_todo_command(["update", "abc", "--title", "new title"])
        assert result.returncode == 2  # argparse will exit with code 2 for invalid type
        assert "invalid" in result.stderr.lower()

        # Test update with empty title (should fail validation)
        result = run_todo_command(["update", "1", "--title", ""])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test update with title that's too long
        long_title = "a" * 201
        result = run_todo_command(["update", "1", "--title", long_title])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test update with description that's too long
        long_desc = "a" * 1001
        result = run_todo_command(["update", "1", "--description", long_desc])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

    def test_delete_command_error_scenarios(self):
        """Test error scenarios for the delete command."""
        # Test delete with non-existent task ID
        result = run_todo_command(["delete", "999"])
        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

        # Test delete with invalid task ID (negative)
        result = run_todo_command(["delete", "-1"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test delete with invalid task ID (zero)
        result = run_todo_command(["delete", "0"])
        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

        # Test delete with non-integer ID
        result = run_todo_command(["delete", "abc"])
        assert result.returncode == 2  # argparse will exit with code 2 for invalid type
        assert "invalid" in result.stderr.lower()

    def test_general_cli_error_scenarios(self):
        """Test general CLI error scenarios."""
        # Test with no command (should show help)
        result = run_todo_command([])
        assert result.returncode == 0  # Help display is successful
        assert "usage:" in result.stdout.lower()

        # Test with unknown command
        result = run_todo_command(["unknown"])
        assert result.returncode == 2  # argparse error
        assert "error:" in result.stderr.lower() or "unrecognized arguments" in result.stderr.lower()

        # Test with invalid argument for add command
        result = run_todo_command(["add"])
        assert result.returncode == 2  # Missing required argument
        assert "error:" in result.stderr.lower() or "the following arguments are required" in result.stderr.lower()

    def test_title_and_description_validation_scenarios(self):
        """Test validation of titles and descriptions with special characters."""
        # Add a task with valid special characters
        result = run_todo_command(["add", "Test with special chars: !@#$%^&*()"])
        assert result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Update with valid special characters in description
        result = run_todo_command(["update", str(task_id), "--description", "Special chars: []{}|;:<>?/"])
        assert result.returncode == 0

        # Update with unicode characters
        result = run_todo_command(["update", str(task_id), "--title", "Unicode: café 🌟"])
        assert result.returncode == 0

        # Verify the updates worked
        result = run_todo_command(["list"])
        assert result.returncode == 0
        assert "café" in result.stdout
        assert "Special chars:" in result.stdout

    def test_multiple_validation_errors_in_sequence(self):
        """Test that validation errors are properly handled in sequence."""
        # Test multiple invalid operations in sequence
        # First, try to update a non-existent task (should fail)
        result = run_todo_command(["update", "999", "--title", "new title"])
        assert result.returncode == 2

        # Then try to complete a non-existent task (should fail)
        result = run_todo_command(["complete", "999"])
        assert result.returncode == 2

        # Then try to delete a non-existent task (should fail)
        result = run_todo_command(["delete", "999"])
        assert result.returncode == 2

        # Finally, add a valid task (should succeed)
        result = run_todo_command(["add", "Valid task"])
        assert result.returncode == 0

        # Extract task ID and verify we can perform valid operations
        import re
        match = re.search(r"ID: (\d+)", result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Complete the task (should succeed)
        result = run_todo_command(["complete", str(task_id)])
        assert result.returncode == 0

        # Update the task (should succeed)
        result = run_todo_command(["update", str(task_id), "--description", "Updated description"])
        assert result.returncode == 0

        # Delete the task (should succeed)
        result = run_todo_command(["delete", str(task_id)])
        assert result.returncode == 0