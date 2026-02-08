#!/usr/bin/env python3
"""
Test script to demonstrate the todo application functionality.
"""

from src.cli.todo_app import TodoApp
import sys
from io import StringIO

def test_todo_app():
    """Test the TodoApp functionality."""
    print("Testing Todo CLI Application...\n")

    # Create app instance
    app = TodoApp()

    # Test adding tasks
    print("1. Adding tasks:")
    app.handle_add("Buy groceries", "Milk, eggs, bread")
    app.handle_add("Finish report", "Complete the quarterly report")

    print("\n2. Listing tasks:")
    app.handle_list()

    print("\n3. Updating a task:")
    app.handle_update(1, "Buy weekly groceries", "Milk, eggs, bread, fruits")

    print("\n4. Marking task as complete:")
    app.handle_complete(1)

    print("\n5. Listing tasks again:")
    app.handle_list()

    print("\n6. Marking task as incomplete:")
    app.handle_incomplete(1)

    print("\n7. Final listing:")
    app.handle_list()

    print("\n8. Deleting a task:")
    # Simulate user input 'y' for confirmation
    import builtins
    original_input = builtins.input
    builtins.input = lambda _: 'y'
    try:
        app.handle_delete(1)
    finally:
        builtins.input = original_input

    print("\n9. Final list after deletion:")
    app.handle_list()

if __name__ == "__main__":
    test_todo_app()