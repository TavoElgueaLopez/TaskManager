# test_task_manager.py
import unittest
import io
import sys
import os
import tempfile
from task_manager import TaskManager, Task

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.json')
        self.temp_file.close()
        self.manager = TaskManager()
        self.manager.FILENAME = self.temp_file.name

    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)

    def test_add_task(self):
        """Test adding a task."""
        self.manager.add_task("Test task")
        self.assertEqual(len(self.manager._tasks), 1)
        self.assertEqual(self.manager._tasks[0].description, "Test task")
        self.assertEqual(self.manager._tasks[0].id, 1)
        self.assertFalse(self.manager._tasks[0].completed)
        self.assertEqual(self.manager._next_id, 2)

    def test_list_tasks_empty(self):
        """Test listing tasks when empty."""
        captured_output = io.StringIO()
        sys.stdout = captured_output
        try:
            self.manager.list_tasks()
            output = captured_output.getvalue()
            self.assertIn("No hay tareas.", output)
        finally:
            sys.stdout = sys.__stdout__

    def test_list_tasks_with_tasks(self):
        """Test listing tasks with some tasks."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        captured_output = io.StringIO()
        sys.stdout = captured_output
        try:
            self.manager.list_tasks()
            output = captured_output.getvalue()
            self.assertIn("[✗] 1: Task 1", output)
            self.assertIn("[✗] 2: Task 2", output)
        finally:
            sys.stdout = sys.__stdout__

    def test_complete_task_valid(self):
        """Test completing a valid task."""
        self.manager.add_task("Test task")
        captured_output = io.StringIO()
        sys.stdout = captured_output
        try:
            self.manager.complete_task(1)
            output = captured_output.getvalue()
            self.assertIn("Tarea completada", output)
            self.assertTrue(self.manager._tasks[0].completed)
        finally:
            sys.stdout = sys.__stdout__

    def test_complete_task_invalid(self):
        """Test completing an invalid task ID."""
        captured_output = io.StringIO()
        sys.stdout = captured_output
        try:
            self.manager.complete_task(999)
            output = captured_output.getvalue()
            self.assertIn("No se encontró la tarea con ID 999", output)
        finally:
            sys.stdout = sys.__stdout__

    def test_delete_task_valid(self):
        """Test deleting a valid task."""
        self.manager.add_task("Test task")
        captured_output = io.StringIO()
        sys.stdout = captured_output
        try:
            self.manager.delete_task(1)
            output = captured_output.getvalue()
            self.assertIn("Tarea eliminada", output)
            self.assertEqual(len(self.manager._tasks), 0)
        finally:
            sys.stdout = sys.__stdout__

    def test_delete_task_invalid(self):
        """Test deleting an invalid task ID."""
        captured_output = io.StringIO()
        sys.stdout = captured_output
        try:
            self.manager.delete_task(999)
            output = captured_output.getvalue()
            self.assertIn("No se encontró la tarea con ID 999", output)
        finally:
            sys.stdout = sys.__stdout__

class TestTask(unittest.TestCase):
    def test_task_str_incomplete(self):
        """Test Task __str__ for incomplete task."""
        task = Task(1, "Test task", False)
        self.assertEqual(str(task), "[✗] 1: Test task")

    def test_task_str_complete(self):
        """Test Task __str__ for complete task."""
        task = Task(1, "Test task", True)
        self.assertEqual(str(task), "[✓] 1: Test task")

if __name__ == '__main__':
    unittest.main()