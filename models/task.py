"""
Task model for the CLI tool.
"""


class Task:
    """Task class representing a task in the system"""
    
    _id_counter = 0
    
    def __init__(self, title, status="pending", assigned_to=None, project=None):
        Task._id_counter += 1
        self._id = Task._id_counter
        self._title = title
        self._status = status
        self._assigned_to = assigned_to
        self._project = project
    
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
    def status(self):
        """Get the status."""
        return self._status
    
    @status.setter
    def status(self, value):
        """Set the status."""
        valid_statuses = ['pending', 'in-progress', 'completed']
        if value not in valid_statuses:
            raise ValueError(f"Status must be one of: {', '.join(valid_statuses)}")
        self._status = value
    
    @property
    def assigned_to(self):
        """Get the assigned user."""
        return self._assigned_to
    
    @assigned_to.setter
    def assigned_to(self, value):
        """Set the assigned user."""
        self._assigned_to = value
    
    @property
    def project(self):
        """Get the project."""
        return self._project
    
    @project.setter
    def project(self, value):
        """Set the project."""
        self._project = value
    
    def to_dict(self):
        """Convert task to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'title': self.title,
            'status': self.status,
            'assigned_to': self.assigned_to,
            'project': self.project
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create a Task instance from a dictionary."""
        task = cls(
            data['title'],
            data.get('status', 'pending'),
            data.get('assigned_to'),
            data.get('project')
        )
        task._id = data['id']
        return task
    
    def __str__(self):
        """String representation of the task."""
        assigned_info = f", Assigned to: {self.assigned_to}" if self.assigned_to else ""
        project_info = f", Project: {self.project}" if self.project else ""
        return f"Task(ID: {self.id}, Title: {self.title}, Status: {self.status}{assigned_info}{project_info})"
    
    def __repr__(self):
        """Representation of the task."""
        return f"Task(id={self.id}, title='{self.title}', status='{self.status}')"
