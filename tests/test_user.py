"""
Unit tests for the User model.
"""
import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.user import User, Person


class TestPerson(unittest.TestCase):
    """Test cases for the Person class."""
    
    def setUp(self):
        """Reset the ID counter before each test."""
        Person._id_counter = 0
    
    def test_person_creation(self):
        """Test creating a person."""
        person = Person("John Doe", "john@example.com")
        self.assertEqual(person.name, "John Doe")
        self.assertEqual(person.email, "john@example.com")
        self.assertEqual(person.id, 1)
    
    def test_person_name_property(self):
        """Test the name property getter and setter."""
        person = Person("Jane", "jane@example.com")
        self.assertEqual(person.name, "Jane")
        
        person.name = "Jane Smith"
        self.assertEqual(person.name, "Jane Smith")
    
    def test_person_invalid_name(self):
        """Test that empty name raises error."""
        person = Person("Test", "test@example.com")
        with self.assertRaises(ValueError):
            person.name = ""
    
    def test_person_email_property(self):
        """Test the email property getter and setter."""
        person = Person("Bob", "bob@example.com")
        self.assertEqual(person.email, "bob@example.com")
        
        person.email = "bob.new@example.com"
        self.assertEqual(person.email, "bob.new@example.com")
    
    def test_person_invalid_email(self):
        """Test that invalid email raises error."""
        person = Person("Test", "test@example.com")
        with self.assertRaises(ValueError):
            person.email = "invalid"


class TestUser(unittest.TestCase):
    """Test cases for the User class."""
    
    def setUp(self):
        """Reset the ID counter before each test."""
        Person._id_counter = 0
    
    def test_user_creation(self):
        """Test creating a user."""
        user = User("Alice", "alice@example.com")
        self.assertEqual(user.name, "Alice")
        self.assertEqual(user.email, "alice@example.com")
        self.assertEqual(len(user.projects), 0)
    
    def test_user_inheritance(self):
        """Test that User inherits from Person."""
        user = User("Bob", "bob@example.com")
        self.assertIsInstance(user, Person)
        self.assertIsInstance(user, User)
    
    def test_add_project(self):
        """Test adding a project to a user."""
        user = User("Charlie", "charlie@example.com")
        user.add_project("Project 1")
        user.add_project("Project 2")
        self.assertEqual(len(user.projects), 2)
    
    def test_to_dict(self):
        """Test converting user to dictionary."""
        user = User("Dave", "dave@example.com")
        user.add_project("Project A")
        
        data = user.to_dict()
        self.assertEqual(data['name'], "Dave")
        self.assertEqual(data['email'], "dave@example.com")
        self.assertEqual(len(data['projects']), 1)
    
    def test_from_dict(self):
        """Test creating user from dictionary."""
        data = {
            'id': 5,
            'name': "Eve",
            'email': "eve@example.com",
            'projects': ["Project X", "Project Y"]
        }
        
        user = User.from_dict(data)
        self.assertEqual(user.name, "Eve")
        self.assertEqual(user.email, "eve@example.com")
        self.assertEqual(len(user.projects), 2)
        self.assertEqual(user.id, 5)
    
    def test_str_representation(self):
        """Test string representation of user."""
        user = User("Frank", "frank@example.com")
        str_repr = str(user)
        self.assertIn("Frank", str_repr)
        self.assertIn("frank@example.com", str_repr)


if __name__ == '__main__':
    unittest.main()
