"""
Unit tests for file I/O utilities.
"""
import unittest
import sys
import os
import json
import tempfile
import shutil

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.file_io import load_data, save_data, clear_data, DATA_FILE


class TestFileIO(unittest.TestCase):
    """Test cases for file I/O utilities."""
    
    def setUp(self):
        """Create a temporary directory for testing."""
        self.test_dir = tempfile.mkdtemp()
        self.original_data_file = DATA_FILE
        
        # Override DATA_FILE for testing
        import utils.file_io as file_io_module
        file_io_module.DATA_FILE = os.path.join(self.test_dir, 'test_data.json')
    
    def tearDown(self):
        """Clean up temporary directory."""
        shutil.rmtree(self.test_dir)
        
        # Restore original DATA_FILE
        import utils.file_io as file_io_module
        file_io_module.DATA_FILE = self.original_data_file
    
    def test_load_data_creates_file(self):
        """Test that load_data creates the file if it doesn't exist."""
        import utils.file_io as file_io_module
        data = load_data()
        
        self.assertTrue(os.path.exists(file_io_module.DATA_FILE))
        self.assertIn('users', data)
        self.assertIn('projects', data)
        self.assertIn('tasks', data)
    
    def test_save_and_load_data(self):
        """Test saving and loading data."""
        test_data = {
            'users': [{'name': 'Alice', 'email': 'alice@example.com'}],
            'projects': [{'title': 'Project 1'}],
            'tasks': [{'title': 'Task 1'}]
        }
        
        save_data(test_data)
        loaded_data = load_data()
        
        self.assertEqual(len(loaded_data['users']), 1)
        self.assertEqual(loaded_data['users'][0]['name'], 'Alice')
        self.assertEqual(len(loaded_data['projects']), 1)
        self.assertEqual(len(loaded_data['tasks']), 1)
    
    def test_clear_data(self):
        """Test clearing all data."""
        # Add some data first
        test_data = {
            'users': [{'name': 'Bob'}],
            'projects': [{'title': 'Project'}],
            'tasks': [{'title': 'Task'}]
        }
        save_data(test_data)
        
        # Clear the data
        clear_data()
        loaded_data = load_data()
        
        self.assertEqual(len(loaded_data['users']), 0)
        self.assertEqual(len(loaded_data['projects']), 0)
        self.assertEqual(len(loaded_data['tasks']), 0)
    
    def test_load_malformed_json(self):
        """Test loading malformed JSON data."""
        import utils.file_io as file_io_module
        
        # Create directory
        os.makedirs(os.path.dirname(file_io_module.DATA_FILE), exist_ok=True)
        
        # Write malformed JSON
        with open(file_io_module.DATA_FILE, 'w') as f:
            f.write("{ invalid json }")
        
        # Should return empty data structure
        data = load_data()
        self.assertIn('users', data)
        self.assertIn('projects', data)
        self.assertIn('tasks', data)


if __name__ == '__main__':
    unittest.main()
