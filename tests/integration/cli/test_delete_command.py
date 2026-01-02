"""
Integration tests for the delete command in the CLI.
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


class TestDeleteCommandIntegration:
    def test_delete_task_success(self):
        """Integration test: delete a task successfully."""
        # Add a task first
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID from the output
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Initially verify the task exists
        list_result_before = run_todo_command(["list"])
        assert "Test task" in list_result_before.stdout

        # Delete the task
        delete_result = run_todo_command(["delete", str(task_id)])
        assert delete_result.returncode == 0
        assert f"Task {task_id} deleted successfully" in delete_result.stdout

        # Verify the task is gone by listing tasks
        list_result_after = run_todo_command(["list"])
        assert list_result_after.returncode == 0
        assert "No tasks found" in list_result_after.stdout  # Should be empty

    def test_delete_task_with_multiple_tasks(self):
        """Integration test: delete one task among multiple tasks."""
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

        # Initially verify all tasks exist
        list_result_before = run_todo_command(["list"])
        assert list_result_before.returncode == 0
        assert "Task 1" in list_result_before.stdout
        assert "Task 2" in list_result_before.stdout
        assert "Task 3" in list_result_before.stdout

        # Delete task 2
        delete_result = run_todo_command(["delete", str(id2)])
        assert delete_result.returncode == 0
        assert f"Task {id2} deleted successfully" in delete_result.stdout

        # Verify that task 2 is gone but others remain
        list_result_after = run_todo_command(["list"])
        assert list_result_after.returncode == 0
        assert "Task 1" in list_result_after.stdout
        assert "Task 2" not in list_result_after.stdout
        assert "Task 3" in list_result_after.stdout

    def test_delete_task_not_found(self):
        """Integration test: try to delete a non-existent task."""
        result = run_todo_command(["delete", "999"])

        assert result.returncode == 2  # Resource not found
        assert "not found" in result.stderr.lower()

    def test_delete_task_invalid_id_negative(self):
        """Integration test: try to delete a task with negative ID."""
        result = run_todo_command(["delete", "-1"])

        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

    def test_delete_task_invalid_id_zero(self):
        """Integration test: try to delete a task with zero ID."""
        result = run_todo_command(["delete", "0"])

        assert result.returncode == 1  # Validation error
        assert "error:" in result.stderr.lower()

    def test_delete_all_tasks(self):
        """Integration test: delete all tasks."""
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

        # Initially verify all tasks exist
        list_result_before = run_todo_command(["list"])
        assert list_result_before.returncode == 0
        assert list_result_before.stdout.count("Task") == 3

        # Delete all tasks one by one
        delete1_result = run_todo_command(["delete", str(id1)])
        assert delete1_result.returncode == 0

        delete2_result = run_todo_command(["delete", str(id2)])
        assert delete2_result.returncode == 0

        delete3_result = run_todo_command(["delete", str(id3)])
        assert delete3_result.returncode == 0

        # Verify no tasks remain
        list_result_after = run_todo_command(["list"])
        assert list_result_after.returncode == 0
        assert "No tasks found" in list_result_after.stdout

    def test_delete_task_then_add_new(self):
        """Integration test: delete a task then add a new one."""
        # Add a task
        add_result = run_todo_command(["add", "Original task"])
        assert add_result.returncode == 0

        # Extract the task ID
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Delete the task
        delete_result = run_todo_command(["delete", str(task_id)])
        assert delete_result.returncode == 0

        # Add a new task
        new_add_result = run_todo_command(["add", "New task"])
        assert new_add_result.returncode == 0

        # Verify the new task exists and has a different ID
        list_result = run_todo_command(["list"])
        assert list_result.returncode == 0
        assert "New task" in list_result.stdout
        assert "Original task" not in list_result.stdout

    def test_delete_task_with_status_changes(self):
        """Integration test: delete a task that has had status changes."""
        # Add a task and change its status
        add_result = run_todo_command(["add", "Status test task"])
        assert add_result.returncode == 0

        # Extract the task ID
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Mark as complete
        complete_result = run_todo_command(["complete", str(task_id)])
        assert complete_result.returncode == 0

        # Verify it's marked as complete
        list_result = run_todo_command(["list"])
        assert "completed" in list_result.stdout

        # Delete the task
        delete_result = run_todo_command(["delete", str(task_id)])
        assert delete_result.returncode == 0
        assert f"Task {task_id} deleted successfully" in delete_result.stdout

        # Verify the task is gone
        final_list = run_todo_command(["list"])
        assert "No tasks found" in final_list.stdout

    def test_delete_same_task_twice(self):
        """Integration test: try to delete the same task twice."""
        # Add a task
        add_result = run_todo_command(["add", "Test task"])
        assert add_result.returncode == 0

        # Extract the task ID
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Delete the task first time
        delete1_result = run_todo_command(["delete", str(task_id)])
        assert delete1_result.returncode == 0
        assert f"Task {task_id} deleted successfully" in delete1_result.stdout

        # Try to delete the same task again
        delete2_result = run_todo_command(["delete", str(task_id)])
        assert delete2_result.returncode == 2  # Resource not found
        assert "not found" in delete2_result.stderr.lower()

    def test_delete_task_with_description(self):
        """Integration test: delete a task that has a description."""
        # Add a task with description
        add_result = run_todo_command(["add", "Task with description", "-d", "This is a description"])
        assert add_result.returncode == 0

        # Extract the task ID
        import re
        match = re.search(r"ID: (\d+)", add_result.stdout)
        assert match, "Could not extract task ID from add result"
        task_id = int(match.group(1))

        # Verify the task exists with description
        list_result_before = run_todo_command(["list"])
        assert "Task with description" in list_result_before.stdout
        assert "This is a description" in list_result_before.stdout

        # Delete the task
        delete_result = run_todo_command(["delete", str(task_id)])
        assert delete_result.returncode == 0

        # Verify the task is gone
        list_result_after = run_todo_command(["list"])
        assert "No tasks found" in list_result_after.stdout