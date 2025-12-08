"""
Unit tests for the Project model.
"""
import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.project import Project


class TestProject(unittest.TestCase):
    """Test cases for the Project class."""
    
    def setUp(self):
        """Reset the ID counter before each test."""
        Project._id_counter = 0
    
    def test_project_creation(self):
        """Test creating a project."""
        project = Project("My Project", "Description", "2025-12-31", "Alice")
        self.assertEqual(project.title, "My Project")
        self.assertEqual(project.description, "Description")
        self.assertEqual(project.due_date, "2025-12-31")
        self.assertEqual(project.owner, "Alice")
        self.assertEqual(project.id, 1)
    
    def test_project_minimal_creation(self):
        """Test creating a project with minimal parameters."""
        project = Project("Simple Project")
        self.assertEqual(project.title, "Simple Project")
        self.assertEqual(project.description, "")
        self.assertIsNone(project.due_date)
        self.assertIsNone(project.owner)
    
    def test_project_title_property(self):
        """Test the title property getter and setter."""
        project = Project("Original Title")
        self.assertEqual(project.title, "Original Title")
        
        project.title = "New Title"
        self.assertEqual(project.title, "New Title")
    
    def test_project_invalid_title(self):
        """Test that empty title raises error."""
        project = Project("Valid Title")
        with self.assertRaises(ValueError):
            project.title = ""
    
    def test_add_task(self):
        """Test adding tasks to a project."""
        project = Project("Project with Tasks")
        project.add_task("Task 1")
        project.add_task("Task 2")
        self.assertEqual(len(project.tasks), 2)
    
    def test_to_dict(self):
        """Test converting project to dictionary."""
        project = Project("Test Project", "Test Desc", "2025-06-01", "Bob")
        project.add_task("Task A")
        
        data = project.to_dict()
        self.assertEqual(data['title'], "Test Project")
        self.assertEqual(data['description'], "Test Desc")
        self.assertEqual(data['due_date'], "2025-06-01")
        self.assertEqual(data['owner'], "Bob")
        self.assertEqual(len(data['tasks']), 1)
    
    def test_from_dict(self):
        """Test creating project from dictionary."""
        data = {
            'id': 3,
            'title': "Restored Project",
            'description': "From dict",
            'due_date': "2025-07-15",
            'owner': "Charlie",
            'tasks': ["Task X", "Task Y"]
        }
        
        project = Project.from_dict(data)
        self.assertEqual(project.title, "Restored Project")
        self.assertEqual(project.description, "From dict")
        self.assertEqual(project.due_date, "2025-07-15")
        self.assertEqual(project.owner, "Charlie")
        self.assertEqual(len(project.tasks), 2)
        self.assertEqual(project.id, 3)
    
    def test_str_representation(self):
        """Test string representation of project."""
        project = Project("Display Project", owner="Dave")
        str_repr = str(project)
        self.assertIn("Display Project", str_repr)
        self.assertIn("Dave", str_repr)


if __name__ == '__main__':
    unittest.main()
