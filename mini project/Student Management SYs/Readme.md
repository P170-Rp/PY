# Student Management System

A Python console application for managing student records, subject marks, and academic results. Data is stored locally in JSON files, so no database or external Python package is required.

## Features

- Add, view, search, update, and delete student records
- Store a student's name, department, and roll number
- Add and update marks for individual subjects
- Validate marks to ensure they are between `0` and `100`
- Calculate total marks, percentage, grade, and pass/fail status
- Search for saved results or display all saved results
- Persist student and result data between runs

## Project Structure

```text
Student Management SYs/
|-- main.py
|-- student.py
|-- result.py
|-- fileConfig.py
|-- Readme.md
`-- Data/
    |-- studentData.json
    `-- studentResult.json
```

| File | Purpose |
|---|---|
| `main.py` | Runs the interactive console menu |
| `student.py` | Handles student records and subject marks |
| `result.py` | Calculates and manages student results |
| `fileConfig.py` | Loads and saves JSON data files |
| `Data/studentData.json` | Stores student names, departments, and marks |
| `Data/studentResult.json` | Stores calculated results |

## Requirements

- Python 3
- Standard library modules only (`json` and `os`)

## Installation and Run

1. Clone or download the project.
2. Open a terminal in the project directory.
3. Run the application:

```powershell
python main.py
```

The application opens in the terminal and displays the following menu:

```text
=======Student Student Management App======
1. Add Student.
2. View Students.
3. Search Student.
4. Delete Student.
5. Update Student.
6. Add Marks.
7. Update Marks.
8. Calculate Result.
9. Search Result.
10. All Results
11. Exit
```

## Menu Guide

| Option | Action |
|---:|---|
| 1 | Add a student using a unique roll number |
| 2 | Display every student record |
| 3 | Search for a student and view their marks |
| 4 | Delete a student by roll number |
| 5 | Update a student's name or department |
| 6 | Add a subject mark for an existing student |
| 7 | Update an existing subject mark |
| 8 | Calculate and save a student's result |
| 9 | View a saved result by roll number |
| 10 | Display every saved result |
| 11 | Exit the application |

## Example Usage

1. Select `1` and enter a roll number, name, and department.
2. Select `6` to add marks such as `Math: 80`.
3. Repeat for each subject.
4. Select `8` to calculate the result.
5. Select `9` or `10` to view saved results.

## Data Storage

### Student Data

Student records are stored in `Data/studentData.json`:

```json
{
    "1": {
        "name": "Pravin Jadhav",
        "department": "IT",
        "marks": {
            "Math": 99,
            "English": 78
        }
    }
}
```

### Result Data

Calculated results are stored in `Data/studentResult.json`:

```json
{
    "1": {
        "name": "Pravin Jadhav",
        "obtained": 177,
        "total_marks": 200,
        "percentage": 88.5,
        "grade": "A",
        "result": "PASS"
    }
}
```

## Result Calculation

The application assumes each subject is graded out of `100`.

```text
Total Marks = Number of Subjects x 100
Obtained Marks = Sum of All Subject Marks
Percentage = (Obtained Marks / Total Marks) x 100
```

### Grade Scale

| Percentage | Grade |
|---:|---|
| 90 or above | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 35 to below 60 | D |
| Below 35 | F |

To receive a `PASS` status, every subject mark must be at least `35`. Any subject mark below `35` gives the student a `FAIL` status.

## Validation

- Enter numeric values for menu choices and marks.
- Roll numbers are used as string keys.
- Duplicate roll numbers and duplicate subject names are not allowed.
- The application prevents marks outside the `0` to `100` range.
- A result cannot be calculated until the student has at least one recorded mark.



[![Architecture diagram](https://gitdiagram.com/diagram-badge.svg)](https://gitdiagram.com/p170-rp/py?utm_source=readme&utm_medium=badge)