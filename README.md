# ELEC 4 – Python Programming (Self-Paced Learning Assignment)

**Name:** Armel Meinard Y. Cruz<br>
**Section:** IV-BSIT B<br>
**Course:** ELEC 4 – Python Programming<br>
**Instructor:** Carl Gustaf Patrik B. Ferrer

## Overview

This repository holds my completed activities for ELEC 4 (Python Programming), split into two sets.

- **Set 1** covers the fundamentals: variables and functions, modules, lists and sets, and exception handling.
- **Set 2** moves on to file handling, recursion, object-oriented programming with classes, and inheritance with polymorphism.

All programs are console applications that use only the Python standard library.

## Prerequisites

- **Python 3.10 or newer** — check with `python --version`
- No external packages are required.

Run each program from inside its activity folder, for example:

```bash
cd set1/p1
python p1_student_calculator.py
```

> On Windows, `py` can be used instead of `python`.

## Activity Summary

### Set 1

| No. | Title | Status | How to Run |
| :-- | :-- | :--: | :-- |
| [p1](set1/p1) | Student Grade Calculator | ✅ done | `python p1_student_calculator.py` |
| [p2](set1/p2) | Modules and the `datetime` Module | ✅ done | `python p2_main.py` |
| [p3](set1/p3) | Student Record Manager (Lists and Sets) | ✅ done | `python p3_record_manager.py` |
| [p4](set1/p4) | Exception Handling | ✅ done | `python p4_exceptions.py` |

### Set 2

| No. | Title | Status | How to Run |
| :-- | :-- | :--: | :-- |
| [p5](set2/p5) | File System and Record Storage | ✅ done | `python p5_file_system.py` |
| [p6](set2/p6) | Recursion | ✅ done | `python p6_recursion.py` |
| [p7](set2/p7) | Classes and Objects | ✅ done | `python p7_classes.py` |
| [p8](set2/p8) | Inheritance and Polymorphism | ✅ done | `python p8_inheretance.py` |

## Activity Details

### P1 – Student Grade Calculator

**Folder:** `set1/p1`

A menu-driven grade calculator. It accepts a chosen number of grades, validates that each one is between 0 and 100, then shows the average, highest grade, lowest grade, and pass/fail status (passing mark is **75**).

```bash
cd set1/p1
python p1_student_calculator.py
```

- Uses a **global** `grades` list with **local** variables inside each function.
- Handles non-numeric input and out-of-range grades with retry loops.
- Functions: `accept_grades()`, `compute_average()`, `get_highest_grade()`, `get_lowest_grade()`, `determine_status()`, `view_results()`.

![Grade calculator](set1/screenshots/p1.png)

### P2 – Modules and the `datetime` Module

**Folder:** `set1/p2`

A grade report generator split into two files. `p2_main.py` collects the student name and grades, while `p2_student_utils.py` holds the reusable computations. The built-in `datetime` module stamps the report with the date and time it was generated.

```bash
cd set1/p2
python p2_main.py
```

- `p2_student_utils.py` exports `calculate_average()`, `determine_status()`, `get_highest_grade()`, and `get_lowest_grade()`.
- Both import styles are shown: `import p2_student_utils` and `from p2_student_utils import calculate_average`.
- The report prints the average, highest grade, lowest grade, status, and generation timestamp.

### P3 – Student Record Manager (Lists and Sets)

**Folder:** `set1/p3`

A menu-driven student list with add, remove, search, and display options.

```bash
cd set1/p3
python p3_record_manager.py
```

- A **list** keeps student names in their original spelling and supports sorting, searching, and removal.
- A **set** stores lowercase versions of the names for fast duplicate detection, so the same student cannot be added twice.
- Searching is case-insensitive and matches partial names.
- The screen clears between menu actions using `os.system("cls" if os.name == "nt" else "clear")`.

| Menu | Add student | Added successfully |
| :---: | :---: | :---: |
| ![Menu](set1/screenshots/p3/p3_menu.png) | ![Add student](set1/screenshots/p3/p3_Add_Student.png) | ![Added successfully](set1/screenshots/p3/p3_Added_Sucessfully.png) |

| Display all | Search | Removed |
| :---: | :---: | :---: |
| ![Display](set1/screenshots/p3/p3_display.png) | ![Search](set1/screenshots/p3/p3_search.png) | ![Removed](set1/screenshots/p3/P3_removed.png) |

### P4 – Exception Handling

**Folder:** `set1/p4`

A menu that demonstrates `try`, `except`, `else`, and `finally` in two scenarios: dividing two numbers and opening a file.

```bash
cd set1/p4
python p4_exceptions.py
```

| Scenario | Exceptions handled | Result |
| :-- | :-- | :-- |
| Division | `ValueError`, `ZeroDivisionError` | Error message instead of a crash |
| Open file | `FileNotFoundError` | Error message instead of a crash |

The `else` block runs only when no exception occurs, and `finally` always runs to confirm the operation finished.

| Successful run | Error handling |
| :---: | :---: |
| ![Exception handler](set1/screenshots/p4.png) | ![File not found](set1/screenshots/p4_error.png) |

### P5 – File System and Record Storage

**Folder:** `set2/p5`

A student record system that persists data to `students.txt` in the working directory. Each line uses the format `ID|Full Name|Course/Section|Average`.

```bash
cd set2/p5
python p5_file_system.py
```

- On startup, existing records are loaded from `students.txt`. If the file does not exist, the program starts with an empty list and says so.
- Records are saved after every add or update.
- Duplicate student IDs are rejected.
- The average is validated to be between 0 and 100 and stored with two decimal places.
- The update option shows the current value in brackets; pressing Enter keeps it.

| Add record | Display all | Search by ID | Update record |
| :---: | :---: | :---: | :---: |
| ![Add](set2/screenshots/p5_add.png) | ![Display](set2/screenshots/p5_display.png) | ![Search](set2/screenshots/p5_search.png) | ![Update](set2/screenshots/p5_update.png) |

### P6 – Recursion

**Folder:** `set2/p6`

A menu that solves five problems with recursive functions instead of loops.

```bash
cd set2/p6
python p6_recursion.py
```

| Option | Function | Description |
| :-- | :-- | :-- |
| 1 | `factorial(n)` | Calculates `n!` |
| 2 | `fibonacci_terms(n)` | Generates the first `n` Fibonacci terms |
| 3 | `fibonacci(n)` | Returns the Fibonacci number at a given position |
| 4 | `sum_numbers(n)` | Sums all integers from 1 to `n` |
| 5 | `search(items, target)` | Recursively checks whether a value is in a list |

- Input is validated with a retry loop for non-integers.
- A `RecursionError` is caught and shown as "Input is too large for recursion" instead of crashing.

![Recursion menu](set2/screenshots/p6_recursion.png)

### P7 – Classes and Objects

**Folder:** `set2/p7`

A small school management system built from three classes.

```bash
cd set2/p7
python p7_classes.py
```

| Class | Responsibility |
| :-- | :-- |
| `Student` | Holds ID, name, age, and grade; can display info, update info, and update the grade. |
| `Subject` | Holds a subject code and name. |
| `Section` | Holds a section name, a subject, and a list of students; can add students, find a student by ID, and display the section. |

- The grade is stored in a **private** attribute (`__grade`) and only changed through `update_grade()`, which rejects values outside 0–100.
- The menu can display section info, add a student, update a student's info, update a grade, and display subject info.
- Duplicate student IDs, invalid ages, invalid grades, and non-numeric input are all handled.

| Add student | Update info | Update grade |
| :---: | :---: | :---: |
| ![Add student](set2/screenshots/p7_add.png) | ![Update info](set2/screenshots/p7_update_info.png) | ![Update grade](set2/screenshots/p7_update_grade.png) |

| Section information | Subject information |
| :---: | :---: |
| ![Section info](set2/screenshots/p7_display_sec_info.png) | ![Subject info](set2/screenshots/p7_display_sub_info.png) |

### P8 – Inheritance and Polymorphism

**Folder:** `set2/p8`

Demonstrates inheritance and polymorphism with a `Person` parent class and `Student` and `Teacher` child classes.

```bash
cd set2/p8
python p8_inheretance.py
```

- `Student` and `Teacher` inherit `name` and `age` from `Person` and call `super().__init__()`.
- Each child class **overrides** `introduce()` with its own output.
- Both object types are stored in one list and `introduce()` is called on each, so the same method call produces different results — that is polymorphism.
- Two students and two teachers are created to show the behaviour.

![Inheritance and polymorphism](set2/screenshots/p8_inheritance.png)

## Repository Structure

```text
ELEC4-Python-Cruz/
├── set1/
│   ├── p1/                   # P1 – grade calculator
│   ├── p2/                   # P2 – modules + datetime
│   ├── p3/                   # P3 – lists and sets
│   ├── p4/                   # P4 – exception handling
│   └── screenshots/
└── set2/
    ├── p5/                   # P5 – file handling (students.txt)
    ├── p6/                   # P6 – recursion
    ├── p7/                   # P7 – classes and objects
    ├── p8/                   # P8 – inheritance and polymorphism
    └── screenshots/
```

## Notes

- `students.txt` in `set2/p5` is the data file used by P5; deleting it resets the records.
- `__pycache__/` and `*.pyc` are git-ignored.
- The P8 file is named `p8_inheretance.py` (as submitted), so use that exact name when running it.
