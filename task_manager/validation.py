from datetime import datetime

def validate_task_title(title):
    # The title must not be empty or only spaces
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty.")
    return True
    
def validate_task_description(description):
    # The description must not be empty or only spaces
    if not description or not description.strip():
        raise ValueError("Task description cannot be empty.")
    return True
    
def validate_due_date(due_date):
    # The due date must be a real date in the format YYYY-MM-DD
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid due date. Please use the format YYYY-MM-DD.")
    return True
