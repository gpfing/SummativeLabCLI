"""
Unit tests for the Task model.
"""
import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.task import Task


class TestTask(unittest.TestCase):
    """Test cases for the Task class."""
    
    def setUp(self):
        """Reset the ID counter before each test."""
        Task._id_counter = 0
    
    def test_task_creation(self):
        """Test creating a task."""
        task = Task("My Task", "in-progress", "Alice", "Project A")
        self.assertEqual(task.title, "My Task")
        self.assertEqual(task.status, "in-progress")
        self.assertEqual(task.assigned_to, "Alice")
        self.assertEqual(task.project, "Project A")
        self.assertEqual(task.id, 1)
    
    def test_task_minimal_creation(self):
        """Test creating a task with minimal parameters."""
        task = Task("Simple Task")
        self.assertEqual(task.title, "Simple Task")
        self.assertEqual(task.status, "pending")
        self.assertIsNone(task.assigned_to)
        self.assertIsNone(task.project)
    
    def test_task_title_property(self):
        """Test the title property getter and setter."""
        task = Task("Original Task")
        self.assertEqual(task.title, "Original Task")
        
        task.title = "Updated Task"
        self.assertEqual(task.title, "Updated Task")
    
    def test_task_invalid_title(self):
        """Test that empty title raises error."""
        task = Task("Valid Task")
        with self.assertRaises(ValueError):
            task.title = ""
    
    def test_task_status_property(self):
        """Test the status property getter and setter."""
        task = Task("Task", "pending")
        self.assertEqual(task.status, "pending")
        
        task.status = "completed"
        self.assertEqual(task.status, "completed")
    
    def test_task_invalid_status(self):
        """Test that invalid status raises error."""
        task = Task("Task")
        with self.assertRaises(ValueError):
            task.status = "invalid-status"
    
    def test_to_dict(self):
        """Test converting task to dictionary."""
        task = Task("Test Task", "completed", "Bob", "Project B")
        
        data = task.to_dict()
        self.assertEqual(data['title'], "Test Task")
        self.assertEqual(data['status'], "completed")
        self.assertEqual(data['assigned_to'], "Bob")
        self.assertEqual(data['project'], "Project B")
    
    def test_from_dict(self):
        """Test creating task from dictionary."""
        data = {
            'id': 5,
            'title': "Restored Task",
            'status': "in-progress",
            'assigned_to': "Charlie",
            'project': "Project C"
        }
        
        task = Task.from_dict(data)
        self.assertEqual(task.title, "Restored Task")
        self.assertEqual(task.status, "in-progress")
        self.assertEqual(task.assigned_to, "Charlie")
        self.assertEqual(task.project, "Project C")
        self.assertEqual(task.id, 5)
    
    def test_str_representation(self):
        """Test string representation of task."""
        task = Task("Display Task", "pending", "Dave")
        str_repr = str(task)
        self.assertIn("Display Task", str_repr)
        self.assertIn("pending", str_repr)
        self.assertIn("Dave", str_repr)


if __name__ == '__main__':
    unittest.main()
