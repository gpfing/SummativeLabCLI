"""
File I/O utilities for managing data persistence.
"""
import json
import os


DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'data.json')


def initialize_data_file():
    """Initialize the data file if it doesn't exist."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    
    if not os.path.exists(DATA_FILE):
        initial_data = {
            'users': [],
            'projects': [],
            'tasks': []
        }
        with open(DATA_FILE, 'w') as f:
            json.dump(initial_data, f, indent=2)


def load_data():
    """
    Load data from the JSON file.
    
    Returns:
        dict: Dictionary containing users, projects, and tasks.
    """
    try:
        initialize_data_file()
        
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
        
        # Ensure all required keys exist
        if 'users' not in data:
            data['users'] = []
        if 'projects' not in data:
            data['projects'] = []
        if 'tasks' not in data:
            data['tasks'] = []
        
        return data
    
    except json.JSONDecodeError as e:
        print(f"Error: Malformed JSON data in {DATA_FILE}")
        print(f"Details: {e}")
        # Return empty data structure
        return {
            'users': [],
            'projects': [],
            'tasks': []
        }
    except FileNotFoundError:
        print(f"Error: Data file not found at {DATA_FILE}")
        initialize_data_file()
        return load_data()
    except Exception as e:
        print(f"Unexpected error loading data: {e}")
        return {
            'users': [],
            'projects': [],
            'tasks': []
        }


def save_data(data):
    """
    Save data to the JSON file.
    
    Args:
        data (dict): Dictionary containing users, projects, and tasks.
    """
    try:
        initialize_data_file()
        
        with open(DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)
    
    except Exception as e:
        print(f"Error saving data: {e}")
        raise


def clear_data():
    """Clear all data (useful for testing)."""
    initial_data = {
        'users': [],
        'projects': [],
        'tasks': []
    }
    save_data(initial_data)
