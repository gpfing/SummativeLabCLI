"""
User model for the CLI tool.
"""


class Person:
    """Base class for persons."""
    
    _id_counter = 0
    
    def __init__(self, name, email):
        Person._id_counter += 1
        self._id = Person._id_counter
        self._name = name
        self._email = email
    
    @property
    def id(self):
        """Get the ID."""
        return self._id
    
    @property
    def name(self):
        """Get the name."""
        return self._name
    
    @name.setter
    def name(self, value):
        """Set the name."""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value
    
    @property
    def email(self):
        """Get the email."""
        return self._email
    
    @email.setter
    def email(self, value):
        """Set the email."""
        if not value or '@' not in value:
            raise ValueError("Invalid email address")
        self._email = value


class User(Person):
    """User class representing a user in the system."""
    
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []
    
    def add_project(self, project):
        """Add a project to this user."""
        self.projects.append(project)
    
    def to_dict(self):
        """Convert user to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'projects': [p.title if hasattr(p, 'title') else p for p in self.projects]
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a User instance from a dictionary."""
        user = cls(data['name'], data['email'])
        user._id = data['id']
        user.projects = data.get('projects', [])
        return user
    
    def __str__(self):
        """String representation of the user."""
        return f"User(ID: {self.id}, Name: {self.name}, Email: {self.email}, Projects: {len(self.projects)})"
    
    def __repr__(self):
        """Representation of the user."""
        return f"User(id={self.id}, name='{self.name}', email='{self.email}')"
