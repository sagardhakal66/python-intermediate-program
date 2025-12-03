import json
import os

TASK_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    return []  

def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def list_tasks(tasks):
    if not tasks:
        print("NO tasks are available right now")
        return
    
    print("\nTO DO LIST:")
    for idx, task in enumerate(tasks, 1):
        status = "√" if task["completed"] else "х"
        print(f"{idx}. {task['title']} [{status}]")
    print()

def add_tasks(tasks):
    title = input("Enter title for task: ").strip()
    
    if title:
        tasks.append({"title": title, "completed": False})
        save_tasks(tasks)
        print("The task has been added successfully!\n")
    else:
        print("Task title cannot be empty.\n")

def delete_task(tasks):
    list_tasks(tasks)
    
    try:
        task_num = int(input("Enter the task number to delete: "))
        
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Task '{removed['title']}' deleted successfully!\n")
        else:
            print("Invalid task number.\n")
    
    except ValueError:
        print("Please enter a valid number.\n")

def mark_done(tasks):
    list_tasks(tasks)
    
    try:
        task_num = int(input("Enter the task number to mark as done: "))
        
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            save_tasks(tasks)
            print(f"Task '{tasks[task_num - 1]['title']}' marked as done!\n")
        else:
            print("Invalid task number.\n")
    
    except ValueError:
        print("Please enter a valid number.\n")

def main():
    tasks = load_tasks()   

    while True:
        print("=====  SAGAR DHAKAL MENU FOR TO DO LIST =====")
        print("1. List Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark as Done")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            list_tasks(tasks)
        elif choice == "2":
            add_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("Exiting the current  program…")
            break
        else:
            print("Invalid choice! Please select between 1-5.\n")

if __name__ == "__main__":
    main()
