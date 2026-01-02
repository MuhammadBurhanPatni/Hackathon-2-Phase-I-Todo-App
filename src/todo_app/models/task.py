from datetime import datetime
from typing import Optional


class Task:
    """
    Represents a single todo item with attributes: ID (unique identifier),
    Title (required text), Description (optional text), Status (complete/incomplete),
    Created timestamp.
    """

    def __init__(self, task_id: int, title: str, description: Optional[str] = None,
                 status: str = "pending", created_at: Optional[datetime] = None):
        """
        Initialize a Task object.

        Args:
            task_id: Unique identifier for the task
            title: Task title/description in short form (1-200 characters)
            description: Detailed task description (optional, 0-1000 characters)
            status: Current completion status ("pending" or "completed")
            created_at: Timestamp when task was created (defaults to now)
        """
        self.id = task_id
        self.title = title
        self.description = description if description is not None else ""
        self.status = status
        self.created_at = created_at if created_at is not None else datetime.now()

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}', created_at={self.created_at})"

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return (self.id == other.id and
                self.title == other.title and
                self.description == other.description and
                self.status == other.status)

    def to_dict(self):
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Create a Task object from a dictionary."""
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            status=data.get("status", "pending"),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.now()
        )