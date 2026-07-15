"""Tests for the example task tracker."""

import sys
import unittest
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from task_tracker import TaskTracker  # noqa: E402


class TaskTrackerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tracker = TaskTracker()

    def test_adds_trimmed_task(self) -> None:
        task = self.tracker.add("  Write documentation  ")

        self.assertEqual("Write documentation", task.title)
        self.assertFalse(task.completed)

    def test_rejects_empty_title(self) -> None:
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            self.tracker.add("   ")

    def test_rejects_case_insensitive_duplicate(self) -> None:
        self.tracker.add("Run tests")

        with self.assertRaisesRegex(ValueError, "already exists"):
            self.tracker.add("run TESTS")

    def test_completes_existing_task(self) -> None:
        self.tracker.add("Review patch")

        completed = self.tracker.complete("review patch")

        self.assertTrue(completed.completed)
        self.assertTrue(self.tracker.list_tasks()[0].completed)

    def test_rejects_unknown_task(self) -> None:
        with self.assertRaisesRegex(ValueError, "not found"):
            self.tracker.complete("Missing task")

    def test_returns_immutable_snapshot(self) -> None:
        self.tracker.add("One")

        tasks = self.tracker.list_tasks()

        self.assertIsInstance(tasks, tuple)
        self.assertEqual(1, len(tasks))


if __name__ == "__main__":
    unittest.main()
