from datetime import datetime
import json

tasks = []

def add_task(task_name,  due_date_str, priority, category_name):
    task = {'name': task_name, 
            'completed': False,
            'due_date': due_date_str,
            'priority': priority,
            'category': category_name
            }
    tasks.append(task)
    print(f"Task Added successfully {task_name} With Due Date: {due_date_str}")
    print(f"Task '{task_name}' added with priority: {priority}")
    print(f"Task '{task_name}' added to category: {category_name}")
def view_task():
        if not tasks:
            print("No task to show!")
            return
        priority_order = {"High": 1, "Medium": 2, "Low": 3}
        sorted_tasks = sorted(tasks, key=lambda x: priority_order.get(x.get('priority', 'Low'), 4))

       
        print("\n--- To-Do List ---")
        for i, task in enumerate(sorted_tasks,1):
            status = "[DONE]" if task['completed']  else "[ ]"
            due_date_str = task.get('due_date','N/A')
            overdue_status = ""
            priority = task.get('priority', 'Low')
            if due_date_str != 'N/A':
                    try:
                        due_date = datetime.strptime(due_date_str, '%Y-%m-%d').date()
                        if due_date < datetime.now().date() and not task['completed']:
                            overdue_status = " (OVERDUE)"
                    except ValueError:
                        overdue_status = " (INVALID DATE)"
            print(f"{i} {status} {task['name']}(Due: {due_date_str}){overdue_status} Priority: {priority}")
        print("--------------\n")
def delete_task(task_number):
        try:
            del_add_task = tasks.pop(task_number - 1)
            print(f"Task '{del_add_task['name']}' deleted successfully.")
        except IndexError:
            print("Error: Invalid task number. No task to delete.")

def save_tasks(tasks, filename="tasks.json"):
    try:
        with open(filename, 'w')as f:
            json.dump(tasks, f, indent=4)
        print("Tasks saved successfully.")
    except IOError:
        print("Error Could not save the file")

def load_task(filename="tasks.json"):
    try:
        with open(filename, 'r') as f:
            loaded_data = json.load(f)

            if loaded_data and isinstance(loaded_data[0], str):
                return [{'name': task, 'completed': False} for task in loaded_data]
            return loaded_data
            
    except (IOError, json.JSONDecodeError):
        print("Error Could not load the file")
        return []

def edit_task(task_number, new_task_name):
    try:
        tasks[task_number - 1]['name'] = new_task_name
        print(f"Task {task_number} updated to {new_task_name}")
    except IndexError:
        print("Error Could not edit the task")

def mark_completed(task_number):
    try:
        tasks[task_number - 1]['completed'] = True
        print(f"Task '{tasks[task_number-1]['name']}' marked as completed.")
    except IndexError:
        print("Invalid task number. Please try again.")

def search_task(keyword):
    found_tasks = [task for task in tasks if keyword.lower() in task['name'].lower()]
    if not found_tasks:
            print(f"No tasks found containing '{keyword}'.")
    else:
        print(f"\n--- Found Tasks for '{keyword}' ---")
        for i, task in enumerate(found_tasks, 1):
            status = "[DONE]" if task['completed'] else "[ ]"
            print(f"{i}. {status} {task['name']}")
        print("------------------------------------\n")

def filter_tasks_by_category(category):

    found_tasks = []
    for task in tasks:
        if task.get('category', 'Uncategorized').lower() == category.lower():
            found_tasks.append(task)

    if not found_tasks:
        print(f"No tasks found in the '{category}' category.")
    else:
        print(f"\n--- Tasks in '{category}' ---")
        for i, task in enumerate(found_tasks, 1):
            status = "[DONE]" if task['completed'] else "[ ]"
            print(f"{i}. {status} {task['name']}")
        print("------------------------------\n")

def main():
    global tasks
    tasks = load_task()
    while True:
        print("OPTIONS")
        print(1, "ADD TASK")
        print(2,"TO VIEW TASK")
        print(3,"Filter Tasks by Category")
        print(4, "DELETE TASK")
        print(5, "EDIT-TASK")
        print(6, "MARK AS DONE")
        print(7, "SEARCH TASK")
        print(8, "EXIT")

       

        try:
            choice = int(input("ENTER THE OPTIONS: "))
            if choice == 1:
                task_name = input("ENTER THE TASK NAME: ")
                due_date_str = input("Enter due date (YYYY-MM-DD, leave blank if none): ")
                priority = input("Enter priority (High, Medium, Low): ").capitalize()
                add_task(task_name, due_date_str, priority, category_name=None)
                
            elif choice == 2:
                view_task()
            elif choice == 3:
                category = input("Enter the category to filter by: ")
                filter_tasks_by_category(category)
            elif choice == 4:
                task_no = int(input("Enter the task number to delete:-"))
                delete_task(task_no)
            elif choice == 5:
                try:
                    view_task()
                    task_number = int(input("Enter the Task Number to Edit:"))
                    new_task_name = input("Enter the new task name: ")
                    edit_task(task_number,new_task_name)
                except ValueError:
                    print("please enter the number")
            elif choice == 6:
                view_task()
                task_num = int(input("Enter task number to mark as completed: "))
                mark_completed(task_num)
            elif choice == 7:
                keyword = input("Enter the Keywordto search for:")
                search_task(keyword)
            elif choice == 8:
                save_tasks(tasks)
                print("GoodBye!")
                break
            else:
                print("Invalid choice")
        except ValueError :
            print("Choose the Above Options 1,2,3,4")


if __name__ =="__main__":
    main()