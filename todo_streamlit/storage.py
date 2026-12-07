import json
import os
from datetime import datetime

FILE_PATH = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_tasks(tasks):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)

def add_task(title, description, priority, due_date):
    tasks = load_tasks()
    new_task = {
        "id": int(datetime.now().timestamp() * 1000),
        "title": title.strip(),
        "description": description.strip(),
        "priority": priority,
        "due_date": str(due_date),
        "completed": False
    }
    tasks.append(new_task)
    save_tasks(tasks)

def toggle_task_status(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break
    save_tasks(tasks)

def delete_task(task_id):
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)
