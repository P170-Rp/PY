# Student Management System

A simple Python console application for managing student records, subject marks, and calculated results. The application stores data locally in JSON files.

## Features

- Add new students
- View all student records
- Search for a student by roll number
- Update student details
- Delete a student record
- Add and update subject marks
- Calculate and save student results
- View percentage and total marks

## Project Structure

```text
Student Management SYs/
|-- main.py
|-- student.py
|-- result.py
|-- Readme.md
`-- Data/
    |-- studentData.json
    `-- studentResult.json
```

## Requirements

- Python 3
- No third-party libraries required

## How to Run

1. Open a terminal.
2. Change to the project directory:

   ```powershell
   cd "C:\Users\lenovo\OneDrive\Desktop\python\mini project\Student Management SYs"
   ```

3. Start the application:

   ```powershell
   python main.py
   ```

## Menu Options

| Option | Description |
|---|---|
| 1 | Add a student |
| 2 | View all students |
| 3 | Search a student |
| 4 | Delete a student |
| 5 | Update student details |
| 6 | Add marks |
| 7 | Update marks |
| 8 | Calculate and save the result |
| 9 | Exit the application |

## Data Storage

Student information and marks are stored in `Data/studentData.json`.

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

Calculated results are stored in `Data/studentResult.json`.

```json
{
  "1": {
    "name": "Pravin Jadhav",
    "obtained": 176,
    "total_marks": 200,
    "percentage": 88.0
  }
}
```

## Result Calculation

The result is calculated using:

```text
Total Marks = Number of Subjects x 100
Percentage = (Obtained Marks / Total Marks) x 100
```

Marks should be entered as values from `0` to `100`.