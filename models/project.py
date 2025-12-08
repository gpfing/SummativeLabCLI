"""
Project model for the CLI tool.
"""


class Project:
    """Project class representing a project in the system."""
    
    _id_counter = 0
    
    def __init__(self, title, description="", due_date=None, owner=None):
        Project._id_counter += 1
        self._id = Project._id_counter
        self._title = title
        self._description = description
        self._due_date = due_date
        self._owner = owner
        self.tasks = []
    
    @property
    def id(self):
        """Get the ID."""
        return self._id
    
    @property
    def title(self):
        """Get the title."""
        return self._title
    
    @title.setter
    def title(self, value):
        """Set the title."""
        if not value or not value.strip():
            raise ValueError("Title cannot be empty")
        self._title = value
    
    @property
    def description(self):
        """Get the description."""
        return self._description
    
    @description.setter
    def description(self, value):
        """Set the description."""
        self._description = value
    
    @property
    def due_date(self):
        """Get the due date."""
        return self._due_date
    
    @due_date.setter
    def due_date(self, value):
        """Set the due date."""
        self._due_date = value
    
    @property
    def owner(self):
        """Get the owner."""
        return self._owner
    
    @owner.setter
    def owner(self, value):
        """Set the owner."""
        self._owner = value
    
    def add_task(self, task):
        """Add a task to this project."""
        self.tasks.append(task)
    
    def to_dict(self):
        """Convert project to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'due_date': self.due_date,
            'owner': self.owner,
            'tasks': [t.title if hasattr(t, 'title') else t for t in self.tasks]
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a Project instance from a dictionary."""
        project = cls(
            data['title'],
            data.get('description', ''),
            data.get('due_date'),
            data.get('owner')
        )
        project._id = data['id']
        project.tasks = data.get('tasks', [])
        return project
    
    def __str__(self):
        """String representation of the project."""
        due_info = f", Due: {self.due_date}" if self.due_date else ""
        owner_info = f", Owner: {self.owner}" if self.owner else ""
        return f"Project(ID: {self.id}, Title: {self.title}{owner_info}{due_info}, Tasks: {len(self.tasks)})"
    
    def __repr__(self):
        """Representation of the project."""
        return f"Project(id={self.id}, title='{self.title}', owner='{self.owner}')"
