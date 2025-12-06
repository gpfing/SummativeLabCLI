# SummativeLabCLI

## Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment**:
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment**:
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Make sure your virtual environment is activated before running commands:
```bash
source venv/bin/activate
```

### Available Commands

#### User Management
```bash
# Add a new user
python main.py add-user --name "Alice" --email "alice@example.com"

# List all users
python main.py list-users
```

#### Project Management
```bash
# Add a project to a user
python main.py add-project --user "Alice" --title "CLI Tool" --description "Build a CLI application" --due-date "2025-12-31"

# List all projects
python main.py list-projects

# List projects for a specific user
python main.py list-projects --user "Alice"
```

#### Task Management
```bash
# Add a task to a project
python main.py add-task --project "CLI Tool" --title "Implement add-task" --status "pending" --assigned-to "Alice"

# List all tasks
python main.py list-tasks

# List tasks for a specific project
python main.py list-tasks --project "CLI Tool"

# Mark a task as complete
python main.py complete-task --title "Implement add-task"
```

## Running Tests

Run the full test suite:
```bash
source venv/bin/activate
python -m pytest tests/ -v
```

Run specific test file:
```bash
python -m pytest tests/test_user.py -v
```

## Examples

```bash
# 1. Add a user
python main.py add-user --name "Bob" --email "bob@example.com"

# 2. Create a project for the user
python main.py add-project --user "Bob" --title "Website Redesign" --description "Modernize company website"

# 3. Add tasks to the project
python main.py add-task --project "Website Redesign" --title "Design mockups" --assigned-to "Bob"
python main.py add-task --project "Website Redesign" --title "Implement frontend"

# 4. View everything
python main.py list-users
python main.py list-projects --user "Bob"
python main.py list-tasks --project "Website Redesign"

# 5. Complete a task
python main.py complete-task --title "Design mockups"
```
