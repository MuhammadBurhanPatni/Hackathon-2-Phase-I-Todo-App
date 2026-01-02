from typing import List, Optional
from .task import Task


class TaskList:
    """
    In-memory collection of Task entities that exists only during the application session.
    Contains 0 to N Task entities with operations for managing the collection.
    """

    def __init__(self):
        """
        Initialize an empty TaskList with an in-memory storage and ID counter.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new Task object to the collection with a unique ID.

        Args:
            title: Task title (required)
            description: Task description (optional)

        Returns:
            The newly created Task object with assigned ID and initial "pending" status
        """
        task = Task(
            task_id=self._next_id,
            title=title,
            description=description,
            status="pending"
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a Task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None,
                    description: Optional[str] = None, status: Optional[str] = None) -> bool:
        """
        Update existing Task attributes.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)
            status: New status (optional)

        Returns:
            True if the task was found and updated, False otherwise
        """
        task = self.get_task(task_id)
        if task:
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if status is not None:
                task.status = status
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Remove Task from collection.

        Args:
            task_id: The ID of the task to remove

        Returns:
            True if the task was found and removed, False otherwise
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def list_tasks(self) -> List[Task]:
        """
        Return all Tasks in collection.

        Returns:
            A list of all Task objects in the collection
        """
        return self._tasks.copy()

    def complete_task(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            True if the task was found and marked complete, False otherwise
        """
        return self.update_task(task_id, status="completed")

    def incomplete_task(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Returns:
            True if the task was found and marked incomplete, False otherwise
        """
        return self.update_task(task_id, status="pending")

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Returns:
            The next ID that will be assigned to a new task
        """
        return self._next_id

    def clear_all_tasks(self):
        """
        Clear all tasks from the collection and reset the ID counter.
        """
        self._tasks.clear()
        self._next_id = 1