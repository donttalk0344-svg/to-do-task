import json
import os
from datetime import datetime
DATA_FILE = "tasks.json"
def load_tasks():
    """Load taks from file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """Save tasks to file"""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def add_task(task_name):
    """Add a new task"""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "name": task_name,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: {task_name}")

def list_task():
    """Display all tasks"""
    tasks = load_tasks()
    if not tasks:
        print("No tasks yet!")
        return
    print("\n YOUR TO-DO LIST:")
    print("-" * 50)
    for task in tasks:
        status = "Y" if task["completed"] else "N"
        print(f"{status} [{task['id']}] {task['name']}")
    print("-" * 50 + "\n")

def mark_complete(task_id):
    """Mark task as completed"""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"completed: {task['name']}")
            return
    print(f"task #{task_id} not found")

def delete_task(task_id):
    """Delete a task"""
    tasks = load_tasks()
    tasks = [t for t in tasks if t["id"] != task_id]
    save_tasks(tasks)
    print(f"Task #{task_id} deleted")

def main():
    """Main menu"""
    while True:
        print("\n TO-DO list app")
        print("1. View all tasks")
        print("2. Add new task")
        print("3. mark task as completed")
        print("4. Delete task")
        print("5. Exit")
        choice = input("\nChoose (1-5): ").strip()

        if choice == "1":
            list_task()
        elif choice == "2":
            task = input("Enter task name: ").strip()
            if task:
                add_task(task)
        elif choice == "3":
            list_task()
            try:
                task_id = int(input("Enter task ID: "))
                mark_complete(task_id)
            except ValueError:
                print("Invalide ID!")
        elif choice == "4":
            list_task()
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(task_id)
            except ValueError:
                print("Invalid ID!")
        elif choice == "5":
            print("goodbye")
            break
        else:
            print("Invalid choice!")
if __name__ == "__main__":
    main()