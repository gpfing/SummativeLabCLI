#!/usr/bin/env python3
"""
CLI Tool for managing users, projects, and tasks.
"""
import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.file_io import load_data, save_data


def add_user(args):
    """Add a new user."""
    data = load_data()
    user = User(args.name, args.email if hasattr(args, 'email') and args.email else f"{args.name.lower().replace(' ', '.')}@example.com")
    data['users'].append(user.to_dict())
    save_data(data)
    print(f"User '{args.name}' added successfully!")


def add_project(args):
    """Add a new project to a user."""
    data = load_data()
    
    # Find user
    user_data = next((u for u in data['users'] if u['name'] == args.user), None)
    if not user_data:
        print(f"Error: User '{args.user}' not found.")
        return
    
    project = Project(
        args.title, 
        args.description if hasattr(args, 'description') and args.description else "",
        args.due_date if hasattr(args, 'due_date') and args.due_date else None,
        args.user
    )
    data['projects'].append(project.to_dict())
    save_data(data)
    print(f"Project '{args.title}' added for user '{args.user}'!")


def add_task(args):
    """Add a new task to a project."""
    data = load_data()
    
    # Find project
    project_data = next((p for p in data['projects'] if p['title'] == args.project), None)
    if not project_data:
        print(f"Error: Project '{args.project}' not found.")
        return
    
    task = Task(
        args.title,
        args.status if hasattr(args, 'status') and args.status else "pending",
        args.assigned_to if hasattr(args, 'assigned_to') and args.assigned_to else None,
        args.project
    )
    data['tasks'].append(task.to_dict())
    save_data(data)
    print(f"Task '{args.title}' added to project '{args.project}'!")


def list_users(args):
    """List all users."""
    data = load_data()
    if not data['users']:
        print("No users found.")
        return
    
    print("\n=== Users ===")
    for user_data in data['users']:
        user = User.from_dict(user_data)
        print(user)


def list_projects(args):
    """List all projects or projects for a specific user."""
    data = load_data()
    projects = data['projects']
    
    if hasattr(args, 'user') and args.user:
        projects = [p for p in projects if p['owner'] == args.user]
    
    if not projects:
        print("No projects found.")
        return
    
    print("\n=== Projects ===")
    for proj_data in projects:
        project = Project.from_dict(proj_data)
        print(project)


def list_tasks(args):
    """List all tasks or tasks for a specific project."""
    data = load_data()
    tasks = data['tasks']
    
    if hasattr(args, 'project') and args.project:
        tasks = [t for t in tasks if t['project'] == args.project]
    
    if not tasks:
        print("No tasks found.")
        return
    
    print("\n=== Tasks ===")
    for task_data in tasks:
        task = Task.from_dict(task_data)
        print(task)


def complete_task(args):
    """Mark a task as complete."""
    data = load_data()
    
    task_data = next((t for t in data['tasks'] if t['title'] == args.title), None)
    if not task_data:
        print(f"Error: Task '{args.title}' not found.")
        return
    
    task_data['status'] = 'completed'
    save_data(data)
    print(f"Task '{args.title}' marked as completed!")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="CLI Tool for managing users, projects, and tasks")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add user command
    parser_add_user = subparsers.add_parser('add-user', help='Add a new user')
    parser_add_user.add_argument('--name', required=True, help='User name')
    parser_add_user.add_argument('--email', help='User email')
    parser_add_user.set_defaults(func=add_user)
    
    # Add project command
    parser_add_project = subparsers.add_parser('add-project', help='Add a new project')
    parser_add_project.add_argument('--user', required=True, help='User name')
    parser_add_project.add_argument('--title', required=True, help='Project title')
    parser_add_project.add_argument('--description', help='Project description')
    parser_add_project.add_argument('--due-date', help='Project due date')
    parser_add_project.set_defaults(func=add_project)
    
    # Add task command
    parser_add_task = subparsers.add_parser('add-task', help='Add a new task')
    parser_add_task.add_argument('--project', required=True, help='Project title')
    parser_add_task.add_argument('--title', required=True, help='Task title')
    parser_add_task.add_argument('--status', help='Task status (default: pending)')
    parser_add_task.add_argument('--assigned-to', help='User assigned to this task')
    parser_add_task.set_defaults(func=add_task)
    
    # List users command
    parser_list_users = subparsers.add_parser('list-users', help='List all users')
    parser_list_users.set_defaults(func=list_users)
    
    # List projects command
    parser_list_projects = subparsers.add_parser('list-projects', help='List all projects')
    parser_list_projects.add_argument('--user', help='Filter by user name')
    parser_list_projects.set_defaults(func=list_projects)
    
    # List tasks command
    parser_list_tasks = subparsers.add_parser('list-tasks', help='List all tasks')
    parser_list_tasks.add_argument('--project', help='Filter by project title')
    parser_list_tasks.set_defaults(func=list_tasks)
    
    # Complete task command
    parser_complete_task = subparsers.add_parser('complete-task', help='Mark a task as complete')
    parser_complete_task.add_argument('--title', required=True, help='Task title')
    parser_complete_task.set_defaults(func=complete_task)
    
    args = parser.parse_args()
    
    if hasattr(args, 'func'):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
