import sys
import json
from pathlib import Path

# Menentukan lokasi file penyimpanan tugas
tasks_file = Path("tasks.json")

# Membuat file JSON jika belum tersedia
if not tasks_file.exists():
    with open(tasks_file, "w", encoding="utf-8") as file:
        json.dump([], file)

# Membaca data tugas dari JSON
try:
    with open(tasks_file, "r", encoding="utf-8") as file:
        tasks = json.load(file)
except json.JSONDecodeError:
    print("Error: The format of tasks.json is invalid.")
    sys.exit(1)
except OSError:
    print("Error: Unable to access tasks.json.")
    sys.exit(1)

# Memastikan struktur data JSON sesuai
if not isinstance(tasks, list):
    print("Error: tasks.json must contain a list of tasks.")
    sys.exit(1)

for task in tasks:
    if not isinstance(task, dict) or not all(key in task for key in ["ID", "Task Name", "Status"]):
        print("Error: Invalid task data in tasks.json.")
        sys.exit(1)
    if not isinstance(task["ID"], int) or not isinstance(task["Task Name"], str) or task["Status"] not in ["Todo", "In Progress", "Done"]:
        print("Error: Invalid task data in tasks.json.")
        sys.exit(1)

# Fungsi untuk menyimpan perubahan ke JSON
def save_tasks(tasks):
    with open(tasks_file, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)

# Fungsi untuk mencari tugas berdasarkan ID atau nama
def find_matches(tasks, identifier):
    matches = []
    for task in tasks:
        if identifier.isdigit():
            if task["ID"] == int(identifier):
                matches.append(task)
        else:
            if task["Task Name"].casefold() == identifier.casefold():
                matches.append(task)
    return matches

# Fungsi untuk menampilkan satu tugas
def display_task(task):
    print(f"ID: {task['ID']}")
    print(f"Task Name: {task['Task Name']}")
    print(f"Status: {task['Status']}")
    print("---------------------")

# Memastikan command telah dimasukkan
command = sys.argv

if len(command) < 2:
    print("Error: No command has been entered.")
    sys.exit(1)

# Menambahkan tugas baru
if command[1] == "add":
    if len(command) != 3:
        print("Error: Please provide exactly one task name.")
        sys.exit(1)

    task_name = command[2].strip()

    if task_name == "":
        print("Error: Task name cannot be empty.")
        sys.exit(1)

    # Memastikan nama tugas belum digunakan
    for task in tasks:
        if task["Task Name"].casefold() == task_name.casefold():
            print("Error: Task name already exists.")
            sys.exit(1)

    # Menghasilkan ID berdasarkan ID terbesar
    noID = 0
    for task in tasks:
        if task["ID"] > noID:
            noID = task["ID"]

    new_task = {
        "ID": noID + 1,
        "Task Name": task_name,
        "Status": "Todo"
    }

    tasks.append(new_task)
    save_tasks(tasks)
    print("Task successfully added.")

# Mengubah status tugas
elif command[1] in ["mark-progres", "mark-done"]:
    if len(command) != 3:
        print("Error: Please provide a task ID or task name.")
        sys.exit(1)

    matches = find_matches(tasks, command[2])

    if len(matches) == 0:
        print("Error: Task not found.")
        sys.exit(1)

    if len(matches) > 1:
        print("Error: Multiple tasks found. Please use task ID.")
        sys.exit(1)

    # Menentukan status berdasarkan command
    if command[1] == "mark-progres":
        matches[0]["Status"] = "In Progress"
        print("Task successfully marked as In Progress.")
    else:
        matches[0]["Status"] = "Done"
        print("Task successfully marked as Done.")

    save_tasks(tasks)

# Menghapus tugas
elif command[1] == "delete":
    if len(command) != 3:
        print("Error: Please provide a task ID or task name.")
        sys.exit(1)

    matches = find_matches(tasks, command[2])

    if len(matches) == 0:
        print("Error: Task not found.")
        sys.exit(1)

    if len(matches) > 1:
        print("Error: Multiple tasks found. Please use task ID.")
        sys.exit(1)

    tasks.remove(matches[0])
    save_tasks(tasks)
    print("Task successfully deleted.")

# Mengubah nama tugas
elif command[1] == "update":
    if len(command) != 4:
        print("Error: Please provide a task ID and a new task name.")
        sys.exit(1)

    new_name = command[3].strip()

    if new_name == "":
        print("Error: Task name cannot be empty.")
        sys.exit(1)

    matches = find_matches(tasks, command[2])

    if len(matches) == 0:
        print("Error: Task not found.")
        sys.exit(1)

    if len(matches) > 1:
        print("Error: Multiple tasks found. Please use task ID.")
        sys.exit(1)

    selected_task = matches[0]

    # Memastikan nama baru tidak digunakan tugas lain
    for task in tasks:
        if task is not selected_task and task["Task Name"].casefold() == new_name.casefold():
            print("Error: Task name already exists.")
            sys.exit(1)

    selected_task["Task Name"] = new_name
    save_tasks(tasks)
    print("Task successfully updated.")

# Menampilkan semua tugas
elif command[1] == "list-all":
    if len(command) != 2:
        print("Error: This command does not require additional arguments.")
        sys.exit(1)

    if not tasks:
        print("No tasks available.")
        sys.exit(0)

    print("===== ALL TASKS =====")
    for task in tasks:
        display_task(task)

# Menampilkan tugas berdasarkan status
elif command[1] in ["list-todo", "list-progres", "list-done"]:
    if len(command) != 2:
        print("Error: This command does not require additional arguments.")
        sys.exit(1)

    # Menghubungkan command dengan status tugas
    status_filter = {
        "list-todo": "Todo",
        "list-progres": "In Progress",
        "list-done": "Done"
    }

    selected_status = status_filter[command[1]]

    # Mengumpulkan tugas yang memiliki status sesuai
    filtered_tasks = []
    for task in tasks:
        if task["Status"] == selected_status:
            filtered_tasks.append(task)

    if not filtered_tasks:
        print(f"No {selected_status} tasks available.")
        sys.exit(0)

    print(f"===== {selected_status.upper()} TASKS =====")
    for task in filtered_tasks:
        display_task(task)

# Menangani command yang tidak dikenal
else:
    print("Error: Unknown command.")
    print("Available commands: add, update, delete, mark-progres, mark-done, list-all, list-todo, list-progres, list-done.")
    sys.exit(1)
