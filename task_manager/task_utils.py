from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list - each task is a dictionary:
# {"title": ..., "description": ..., "due_date": "YYYY-MM-DD", "completed": False}
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    # Check the inputs first - each raises ValueError if something is wrong
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    # index is the task's position in the list (starting from 0)
    if index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [(i, task) for i, task in enumerate(tasks) if not task["completed"]]
    if not pending:
        print("No pending tasks.")
        return
    print("Pending Tasks:")
    for i, task in pending:
        # Show numbers starting from 1 for the user
        print(f"{i + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    # Percentage of tasks that are complete (0 if there are no tasks)
    if not tasks:
        return 0
    completed = sum(1 for task in tasks if task["completed"])
    progress = (completed / len(tasks)) * 100
    return progress
