# Task Tracker CLI

A simple command-line application built with Python to manage daily tasks. This project allows users to create, update, delete, and track tasks through terminal commands, with data stored persistently in a JSON file.

## Project URL

GitHub Repository: https://github.com/putriselly/task-tracker-cli

## Project URL

https://roadmap.sh/projects/task-tracker

## Features

- **Add Tasks** : Create new tasks with automatically generated unique IDs.
- **Update Tasks** : Change the name of an existing task.
- **Delete Tasks** : Remove tasks using their ID or name.
- **Track Progress** : Change task status to `In Progress` or `Done`.
- **List Tasks** : Display all tasks or filter them by status.
- **Persistent Storage** : Store task data in a JSON file.
- **Input Validation** : Handle invalid commands, missing arguments, duplicate task names, and other input errors.

## Built With

- Python
- JSON
- pathlib
- sys

## Project Structure

```text
task-tracker/
│
├── task_tracker.py
├── tasks.json
└── README.md
```

## Requirements

- Python 3.x
- Terminal or command-line interface

No external Python packages are required.

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/putriselly/task-tracker-cli
```

### 2. Navigate to the Project Directory

```bash
cd task-tracker
```

### 3. Run the Application

```bash
python task_tracker.py
```

The application automatically creates `tasks.json` if the file does not exist.

## Usage

Run commands using the following format:

```bash
python task_tracker.py <command> <arguments>
```

### Add a Task

```bash
python task_tracker.py add "Learn Python"
```

### Update a Task

Update a task using its ID or current name:

```bash
python task_tracker.py update 1 "Learn Python OOP"
```

### Delete a Task

```bash
python task_tracker.py delete 1
```

### Mark a Task as In Progress

```bash
python task_tracker.py mark-progres 1
```

### Mark a Task as Done

```bash
python task_tracker.py mark-done 1
```

### List All Tasks

```bash
python task_tracker.py list-all
```

### Filter Tasks by Status

```bash
python task_tracker.py list-todo
python task_tracker.py list-progres
python task_tracker.py list-done
```

## Task Statuses

Each task has one of the following statuses:

| Status | Description |
|---|---|
| Todo | Task has not been started. |
| In Progress | Task is currently being worked on. |
| Done | Task has been completed. |

## Data Storage

Tasks are stored locally in `tasks.json` using JSON format.

Each task contains three attributes:

- `ID` — Automatically generated task identifier.
- `Task Name` — Name or description of the task.
- `Status` — Current task progress.

Example:

```json
[
    {
        "ID": 1,
        "Task Name": "Learn Python",
        "Status": "Todo"
    }
]
```

## Learning Objectives

This project was developed to practice and apply:

- Command-line argument handling using `sys.argv`.
- File handling and persistent data storage.
- JSON serialization and deserialization.
- Python standard library usage.
- Data validation and error handling.
- Functions and code organization.
- Basic CRUD (Create, Read, Update, Delete) operations.

## License

This project is available for educational and personal portfolio purposes.
