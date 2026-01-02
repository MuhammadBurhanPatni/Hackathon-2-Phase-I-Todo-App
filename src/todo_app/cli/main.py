"""
CLI entry point and argument parsing for the todo application.
Implements command-line interface according to the API contract.
"""
import argparse
import sys
import atexit
from typing import Optional

from todo_app.services.task_service import TaskService
from todo_app.utils.logging import logger


class TodoCLI:
    """
    Command-line interface for the todo application.
    Handles argument parsing and command execution.
    """

    def __init__(self):
        """Initialize the CLI with a TaskService instance."""
        self.task_service = TaskService()
        # Register cleanup function to be called on exit
        atexit.register(self._cleanup)

    def _cleanup(self):
        """Cleanup function called on application exit."""
        # Clear all tasks from memory
        self.task_service.clear_all_tasks()

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create the argument parser with all available commands."""
        parser = argparse.ArgumentParser(
            prog="todo",
            description="A command-line todo application for managing daily tasks during one session",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  todo add "Buy groceries" -d "Milk, bread, eggs"
  todo list
  todo complete 1
  todo incomplete 1
  todo update 1 --title "Updated title" --description "Updated description"
  todo delete 1
  todo --interactive

Note: All tasks exist only in memory. Use --interactive for persistent session mode or run individual commands.
            """.strip()
        )

        # Add the interactive flag
        parser.add_argument('--interactive', action='store_true', help='Run in interactive mode')

        # Create subparsers for different commands
        subparsers = parser.add_subparsers(dest="command", help="Available commands", metavar="command")

        # Add command
        add_parser = subparsers.add_parser(
            "add",
            help="Add a new task",
            description="Add a new task with a title and optional description"
        )
        add_parser.add_argument("title", help="Task title (1-200 characters)")
        add_parser.add_argument("-d", "--description", help="Task description (optional, 0-1000 characters)")

        # List command
        list_parser = subparsers.add_parser(
            "list",
            help="List all tasks",
            description="Display all tasks with their ID, status, title, and description"
        )

        # Complete command
        complete_parser = subparsers.add_parser(
            "complete",
            help="Mark a task as complete",
            description="Mark a task as complete by its ID"
        )
        complete_parser.add_argument("id", type=int, help="Task ID to mark as complete")

        # Incomplete command
        incomplete_parser = subparsers.add_parser(
            "incomplete",
            help="Mark a task as incomplete",
            description="Mark a task as incomplete by its ID"
        )
        incomplete_parser.add_argument("id", type=int, help="Task ID to mark as incomplete")

        # Update command
        update_parser = subparsers.add_parser(
            "update",
            help="Update a task",
            description="Update a task's title and/or description by its ID"
        )
        update_parser.add_argument("id", type=int, help="Task ID to update")
        update_parser.add_argument("--title", help="New task title (1-200 characters)")
        update_parser.add_argument("--description", help="New task description (0-1000 characters)")

        # Delete command
        delete_parser = subparsers.add_parser(
            "delete",
            help="Delete a task",
            description="Delete a task by its ID"
        )
        delete_parser.add_argument("id", type=int, help="Task ID to delete")

        return parser

    def run(self, args: Optional[list] = None) -> int:
        """
        Run the CLI application with the given arguments.

        Args:
            args: Command-line arguments (defaults to sys.argv)

        Returns:
            Exit code (0 for success, non-zero for errors)
        """
        parser = self._create_parser()
        parsed_args = parser.parse_args(args)

        # Check if interactive mode was requested
        if getattr(parsed_args, 'interactive', False):
            return self._run_interactive()

        # If no command is provided, show help
        if parsed_args.command is None:
            # If interactive flag wasn't provided but no command was given, start interactive mode
            print("Starting in interactive mode. Type 'help' for commands or 'exit' to quit.")
            return self._run_interactive()

        try:
            # Dispatch to appropriate command handler
            if parsed_args.command == "add":
                return self._handle_add(parsed_args)
            elif parsed_args.command == "list":
                return self._handle_list(parsed_args)
            elif parsed_args.command == "complete":
                return self._handle_complete(parsed_args)
            elif parsed_args.command == "incomplete":
                return self._handle_incomplete(parsed_args)
            elif parsed_args.command == "update":
                return self._handle_update(parsed_args)
            elif parsed_args.command == "delete":
                return self._handle_delete(parsed_args)
            else:
                # This shouldn't happen due to argparse handling, but just in case
                print(f"Unknown command: {parsed_args.command}", file=sys.stderr)
                return 1
        except Exception as e:
            # Handle any application-level exceptions
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1

    def _handle_add(self, args) -> int:
        """Handle the add command."""
        try:
            logger.info(f"Adding task with title: '{args.title}' and description: '{args.description}'")
            task = self.task_service.add_task(args.title, args.description)
            print(f"Task added successfully with ID: {task.id}")
            logger.info(f"Task added successfully with ID: {task.id}")
            return 0
        except Exception as e:
            logger.error(f"Error adding task: {str(e)}")
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1

    def _handle_list(self, args) -> int:
        """Handle the list command."""
        logger.info("Listing all tasks")
        tasks = self.task_service.list_tasks()

        if not tasks:
            print("No tasks found")
            logger.info("No tasks found to list")
            return 0

        # Print header
        print(f"{'ID':<4} {'Status':<10} {'Title':<30} {'Description'}")
        print("-" * 70)

        # Print each task
        for task in tasks:
            status = "completed" if task.status == "completed" else "pending"
            title = task.title if len(task.title) <= 30 else task.title[:27] + "..."
            description = task.description if len(task.description) <= 30 else task.description[:27] + "..."
            print(f"{task.id:<4} {status:<10} {title:<30} {description}")

        logger.info(f"Listed {len(tasks)} tasks")
        return 0

    def _handle_complete(self, args) -> int:
        """Handle the complete command."""
        try:
            logger.info(f"Marking task {args.id} as complete")
            success = self.task_service.complete_task(args.id)
            if success:
                print(f"Task {args.id} marked as complete")
                logger.info(f"Task {args.id} marked as complete successfully")
                return 0
            else:
                error_msg = f"Task with ID {args.id} not found"
                print(f"Error: {error_msg}", file=sys.stderr)
                logger.warning(error_msg)
                return 2  # Resource not found
        except Exception as e:
            logger.error(f"Error completing task {args.id}: {str(e)}")
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1

    def _handle_incomplete(self, args) -> int:
        """Handle the incomplete command."""
        try:
            logger.info(f"Marking task {args.id} as incomplete")
            success = self.task_service.incomplete_task(args.id)
            if success:
                print(f"Task {args.id} marked as incomplete")
                logger.info(f"Task {args.id} marked as incomplete successfully")
                return 0
            else:
                error_msg = f"Task with ID {args.id} not found"
                print(f"Error: {error_msg}", file=sys.stderr)
                logger.warning(error_msg)
                return 2  # Resource not found
        except Exception as e:
            logger.error(f"Error marking task {args.id} as incomplete: {str(e)}")
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1

    def _handle_update(self, args) -> int:
        """Handle the update command."""
        try:
            # At least one of title or description must be provided
            if args.title is None and args.description is None:
                error_msg = "At least one of --title or --description must be provided"
                print(f"Error: {error_msg}", file=sys.stderr)
                logger.warning(error_msg)
                return 1

            logger.info(f"Updating task {args.id} with title: '{args.title}', description: '{args.description}'")
            success = self.task_service.update_task(args.id, args.title, args.description)
            if success:
                print(f"Task {args.id} updated successfully")
                logger.info(f"Task {args.id} updated successfully")
                return 0
            else:
                error_msg = f"Task with ID {args.id} not found"
                print(f"Error: {error_msg}", file=sys.stderr)
                logger.warning(error_msg)
                return 2  # Resource not found
        except Exception as e:
            logger.error(f"Error updating task {args.id}: {str(e)}")
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1

    def _handle_delete(self, args) -> int:
        """Handle the delete command."""
        try:
            logger.info(f"Deleting task {args.id}")
            success = self.task_service.delete_task(args.id)
            if success:
                print(f"Task {args.id} deleted successfully")
                logger.info(f"Task {args.id} deleted successfully")
                return 0
            else:
                error_msg = f"Task with ID {args.id} not found"
                print(f"Error: {error_msg}", file=sys.stderr)
                logger.warning(error_msg)
                return 2  # Resource not found
        except Exception as e:
            logger.error(f"Error deleting task {args.id}: {str(e)}")
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1


    def _run_interactive(self) -> int:
        """Run the application in interactive mode."""
        print("Todo App Interactive Mode - Type 'help' for commands or 'exit' to quit")
        print("Commands: add, list, complete, incomplete, update, delete, help, exit")

        while True:
            try:
                user_input = input("> ").strip()
                if not user_input:
                    continue

                # Parse the input
                parts = user_input.split()
                command = parts[0].lower()

                if command == "exit":
                    print("Goodbye!")
                    break
                elif command == "help":
                    print("Available commands:")
                    print("  add <title> [-d description] - Add a new task")
                    print("  list - List all tasks")
                    print("  complete <id> - Mark task as complete")
                    print("  incomplete <id> - Mark task as incomplete")
                    print("  update <id> [--title new_title] [--description new_description] - Update task")
                    print("  delete <id> - Delete a task")
                    print("  help - Show this help")
                    print("  exit - Exit the application")
                elif command == "add":
                    self._interactive_add(parts[1:])
                elif command == "list":
                    self._interactive_list()
                elif command == "complete":
                    self._interactive_complete(parts[1:])
                elif command == "incomplete":
                    self._interactive_incomplete(parts[1:])
                elif command == "update":
                    self._interactive_update(parts[1:])
                elif command == "delete":
                    self._interactive_delete(parts[1:])
                else:
                    print(f"Unknown command: {command}. Type 'help' for available commands.")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

        return 0

    def _interactive_add(self, args):
        """Handle add command in interactive mode."""
        if len(args) < 1:
            print("Usage: add <title> [-d description]")
            return

        title = args[0]
        description = None

        # Check for -d flag
        if '-d' in args:
            d_index = args.index('-d')
            if d_index + 1 < len(args):
                description = args[d_index + 1]

        try:
            task = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)

    def _interactive_list(self):
        """Handle list command in interactive mode."""
        tasks = self.task_service.list_tasks()

        if not tasks:
            print("No tasks found")
            return

        # Print header
        print(f"{'ID':<4} {'Status':<10} {'Title':<30} {'Description'}")
        print("-" * 70)

        # Print each task
        for task in tasks:
            status = "completed" if task.status == "completed" else "pending"
            title = task.title if len(task.title) <= 30 else task.title[:27] + "..."
            description = task.description if len(task.description) <= 30 else task.description[:27] + "..."
            print(f"{task.id:<4} {status:<10} {title:<30} {description}")

    def _interactive_complete(self, args):
        """Handle complete command in interactive mode."""
        if len(args) < 1:
            print("Usage: complete <id>")
            return

        try:
            task_id = int(args[0])
            success = self.task_service.complete_task(task_id)
            if success:
                print(f"Task {task_id} marked as complete")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        except ValueError:
            print("Error: Task ID must be an integer", file=sys.stderr)
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)

    def _interactive_incomplete(self, args):
        """Handle incomplete command in interactive mode."""
        if len(args) < 1:
            print("Usage: incomplete <id>")
            return

        try:
            task_id = int(args[0])
            success = self.task_service.incomplete_task(task_id)
            if success:
                print(f"Task {task_id} marked as incomplete")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        except ValueError:
            print("Error: Task ID must be an integer", file=sys.stderr)
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)

    def _interactive_update(self, args):
        """Handle update command in interactive mode."""
        if len(args) < 2:
            print("Usage: update <id> [--title new_title] [--description new_description]")
            return

        try:
            task_id = int(args[0])
            new_title = None
            new_description = None

            i = 1
            while i < len(args):
                if args[i] == "--title" and i + 1 < len(args):
                    new_title = args[i + 1]
                    i += 2
                elif args[i] == "--description" and i + 1 < len(args):
                    new_description = args[i + 1]
                    i += 2
                else:
                    i += 1

            if new_title is None and new_description is None:
                print("Error: At least one of --title or --description must be provided", file=sys.stderr)
                return

            success = self.task_service.update_task(task_id, new_title, new_description)
            if success:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        except ValueError:
            print("Error: Task ID must be an integer", file=sys.stderr)
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)

    def _interactive_delete(self, args):
        """Handle delete command in interactive mode."""
        if len(args) < 1:
            print("Usage: delete <id>")
            return

        try:
            task_id = int(args[0])
            success = self.task_service.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
        except ValueError:
            print("Error: Task ID must be an integer", file=sys.stderr)
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)


def main():
    """Main entry point for the CLI application."""
    cli = TodoCLI()
    exit_code = cli.run()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()