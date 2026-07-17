# 📝 Python Todo CLI

A simple command-line Todo application built while learning Python.

This project is part of my Python learning journey as I transition from JavaScript into Python, automation, and eventually Machine Learning.

## Features

* ✅ Add tasks
* 👀 View tasks
* ✏️ Update tasks
* 🗑️ Delete tasks
* 💾 Persistent storage using JSON

## Tech Stack

* Python 3
* JSON
* Git

## Project Structure

```text
.
├── first.py
├── tasks.json
├── .gitignore
└── README.md
```

## Getting Started

### Clone the repository

```bash
git clone https://github.com/Biploper/todo-python.git
cd todo-python
```

### Create a virtual environment

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Run the application

```bash
python first.py
```

## Current Features

* Add new tasks
* View all tasks
* Update existing tasks
* Delete tasks

Tasks are stored locally in `tasks.json`.

## Future Improvements

* Mark tasks as completed
* Search tasks
* Filter completed/pending tasks
* Due dates
* Better input validation
* Colored terminal output
* Refactor repeated file operations into helper functions

## Why I Built This

Rather than learning Python only through syntax exercises, I wanted to build a real project from day one. This Todo CLI helps me practice:

* Functions
* Lists and dictionaries
* JSON file handling
* Loops
* User input
* Basic project structure
* Git and GitHub workflow

## License

This project is open source and available under the MIT License.
