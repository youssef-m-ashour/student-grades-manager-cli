# Student Grades Manager (CLI)

A command-line app to manage students (name, email, grade). You can add students, search, sort by grade, list passed students, and calculate the class average. Data is saved to a CSV file between runs.

This is the **final project of my Python Level 2 course**, built by a team of three.

## Team

| Part | Files |
|------|-------|
| **Youssef Ashour** | `main.py` (menu / user interface), `test_manager.py` (pytest tests), `README.md` |
| Teammate | `manager.py` (core logic), `decorators.py` |
| Teammate | `storage.py` (CSV save/load), `validators.py` (input validation) |

## Features

1. Add a student (name, email, grade)
2. Show all students in a table
3. Search by name and/or email
4. Sort by grade (highest first)
5. Show passed students (grade of 50 or above)
6. Show the class average
0. Exit

Input is validated: names cannot be empty, emails must be well formed and unique, and grades must be whole numbers from 0 to 100. Students are saved to `students.csv`, which is created automatically when you add the first student.

## Setup

Requires Python 3.

```bash
git clone https://github.com/youssef-m-ashour/student-grades-manager-cli.git
cd student-grades-manager-cli
pip install -r requirements.txt
```

Third-party packages: `tabulate` (table display) and `pytest` (testing).

## Usage

```bash
python main.py
```

Example: choose `1`, then enter name `Ali`, email `ali@example.com`, and grade `90`.

## Testing

```bash
pytest
```

or for more detail: `pytest -v`

The test suite has 19 tests covering validation, adding students, searching, sorting, the average, and saving/loading the CSV file.

## Project Structure

| File | Purpose |
|------|---------|
| `main.py` | Menu / user interface |
| `manager.py` | Core logic |
| `decorators.py` | Decorator that prints a start/finish message |
| `validators.py` | Input validation |
| `storage.py` | CSV save/load |
| `test_manager.py` | Pytest tests |
| `requirements.txt` | Dependencies |
