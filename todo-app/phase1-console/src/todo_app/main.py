"""
Main entry point for the Todo Console Application.

This module parses command-line arguments and routes them to the
appropriate CLI methods for processing.
"""
import argparse
from .storage import InMemoryStorage
from .cli import CLI


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure the argument parser.
    
    Returns:
        argparse.ArgumentParser: Configured argument parser
    """
    parser = argparse.ArgumentParser(
        description='A command-line Todo application with in-memory storage'
    )
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Title of the task')
    add_parser.add_argument('description', nargs='?', default='', help='Description of the task')

    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('task_id', type=int, help='ID of the task to update')
    update_parser.add_argument('title', nargs='?', help='New title of the task')
    update_parser.add_argument('description', nargs='?', help='New description of the task')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', type=int, help='ID of the task to delete')

    # Mark command
    mark_parser = subparsers.add_parser('mark', help='Mark a task as complete/incomplete')
    mark_parser.add_argument('task_id', type=int, help='ID of the task to update')
    mark_parser.add_argument('status', choices=['completed', 'incomplete'], 
                            help='Desired status (completed or incomplete)')

    return parser


def main():
    """Main entry point of the application."""
    # Initialize storage and CLI
    storage = InMemoryStorage()
    cli = CLI(storage)
    
    # Create parser and parse arguments
    parser = create_parser()
    args = parser.parse_args()
    
    # Check if a command was provided
    if not args.command:
        parser.print_help()
        return
    
    # Handle the command and print the result
    result = cli.handle_command(args)
    print(result)


if __name__ == "__main__":
    main()