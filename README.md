Python To-Do List App

A simple and robust command-line To-Do list application built with Python. This app allows users to manage their tasks effectively with features for persistent storage, due dates, priorities, and more.

✨ Features
 
    Persistent Storage: All tasks are automatically saved to a tasks.json file, so your list is never lost.

    Task Management: Easily add, view, edit, and delete tasks from the command line.

    Task Status: Mark tasks as completed to track your progress.

    Prioritization: Assign priorities (High, Medium, Low) to tasks and view them in a sorted order.

    Due Dates: Set due dates for tasks and get notifications for overdue items.

    Categorization: Organize tasks by category (e.g., Work, Personal, Shopping).

    Search Functionality: Quickly find tasks using a keyword search.

🚀 How to Run the App

Prerequisites

    Python 3.6 or higher installed on your system.

Steps

    Clone the repository to your local machine:
    Bash

git clone https://github.com/your-username/your-repo-name.git

Navigate to the project directory:
Bash

cd your-repo-name

Run the application from your terminal:
Bash

    python your_app_name.py

    (Note: Replace your_app_name.py with the actual name of your Python file).

💡 Usage

When you run the application, you'll see a menu with a list of options. Simply enter the number corresponding to the action you want to perform.

OPTIONS
1. ADD TASK
2. TO VIEW TASK
3. Filter Tasks by Category
4. DELETE TASK
5. EDIT-TASK
6. MARK AS DONE
7. SEARCH TASK
8. EXIT
ENTER THE OPTIONS: 

The app will then prompt you for any necessary information, such as the task name, due date, or priority.

📝 Code Overview

The application is structured with several functions to handle different features:

    add_task(): Creates a new task with its name, due date, priority, and category.

    view_task(): Displays all tasks, sorted by priority and showing their completion status.

    delete_task(): Removes a task by its number.

    edit_task(): Updates the name of an existing task.

    mark_completed(): Changes a task's status to [DONE].

    search_task(): Finds and displays tasks matching a given keyword.

    filter_tasks_by_category(): Shows only tasks belonging to a specified category.

    save_tasks() & load_task(): Handles reading and writing task data to and from a JSON file.
    Took help of Ai

    main(): The main loop that manages the user interface and calls other functions.

