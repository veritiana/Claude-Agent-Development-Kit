"""A minimal in-memory task tracker used by the starter kit example."""

from dataclasses import dataclass, replace


@dataclass(frozen=True, slots=True)
class Task:
    """A single immutable task."""

    title: str
    completed: bool = False


class TaskTracker:
    """Manage a small collection of uniquely named tasks."""

    def __init__(self) -> None:
        self._tasks: list[Task] = []

    def add(self, title: str) -> Task:
        """Add a new task and return it.

        Titles are trimmed and must be unique case-insensitively.
        """
        normalized = title.strip()
        if not normalized:
            raise ValueError("Task title must not be empty.")

        normalized_key = normalized.casefold()
        if any(task.title.casefold() == normalized_key for task in self._tasks):
            raise ValueError("Task title already exists.")

        task = Task(title=normalized)
        self._tasks.append(task)
        return task

    def complete(self, title: str) -> Task:
        """Mark a task as completed and return the updated task."""
        normalized_key = title.strip().casefold()
        for index, task in enumerate(self._tasks):
            if task.title.casefold() == normalized_key:
                updated = replace(task, completed=True)
                self._tasks[index] = updated
                return updated

        raise ValueError("Task was not found.")

    def list_tasks(self) -> tuple[Task, ...]:
        """Return an immutable snapshot of all tasks."""
        return tuple(self._tasks)
