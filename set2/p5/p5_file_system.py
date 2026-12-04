#Armel Meinard Y. Cruz  
#IV BSIT B
#p1_grade_calculator.py
#11/19/2026

import os

FILE_PATH = "students.txt"
SEPARATOR = "|"


def load_students(path):
    students = []
    if not os.path.exists(path):
        print(f"'{path}' not found. Starting with an empty list.")
        return students

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(SEPARATOR)
            if len(parts) == 4:
                students.append(parts)
    return students


def save_students(students, path):
    try:
        with open(path, "w", encoding="utf-8") as file:
            for record in students:
                file.write(SEPARATOR.join(record) + "\n")
        print("Changes saved.")
    except OSError as e:
        print(f"Error saving file: {e}")


def get_average(current=None):
    hint = f" [{current}]" if current is not None else ""
    while True:
        raw = input(f"General average (0-100){hint}: ").strip()
        if raw == "" and current is not None:
            return current
        try:
            avg = float(raw)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if 0 <= avg <= 100:
            return f"{avg:.2f}"
        print("Average must be between 0 and 100.")


def find_student(students, student_id):
    for record in students:
        if record[0].lower() == student_id.lower():
            return record
    return None


def print_records(records):
    print(f"\n{'ID':<12}{'Full Name':<25}{'Course/Section':<18}{'Average':>8}")
    print("-" * 75)
    for record in records:
        print(f"{record[0]:<12}{record[1]:<25}{record[2]:<18}{record[3]:>8}")


def add_student(students):
    student_id = input("Student ID: ").strip()
    if not student_id:
        print("ID cannot be empty.")
        return
    if find_student(students, student_id):
        print("A student with that ID already exists.")
        return

    name = input("Full name: ").strip()
    course = input("Course/Section: ").strip()
    avg = get_average()

    students.append([student_id, name, course, avg])
    save_students(students, FILE_PATH)


def display_all(students):
    if not students:
        print("No records found.")
        return
    print_records(students)


def search_by_id(students):
    student_id = input("Enter student ID: ").strip()
    record = find_student(students, student_id)
    if record:
        print_records([record])
    else:
        print("No student found with that ID.")


def update_student(students):
    while True:
        student_id = input("Enter student ID to update (blank to cancel): ").strip()
        if not student_id:
            print("Update cancelled.")
            return
        record = find_student(students, student_id)
        if record:
            break
        print("No student found with that ID. Try again.")
        
    print_records([record])
    print("Press Enter to keep the current value.")

    name = input(f"Full name [{record[1]}]: ").strip()
    course = input(f"Course/Section [{record[2]}]: ").strip()
    avg = get_average(current=record[3])

    if name:
        record[1] = name
    if course:
        record[2] = course
    record[3] = avg

    save_students(students, FILE_PATH)

    with open(FILE_PATH, "r", encoding="utf-8") as file:
        print("\nUpdated Records:")
        print(file.read())


def main():
    students = load_students(FILE_PATH)
    print(f"Loaded {len(students)} record(s).")

    while True:
        print("\n=== Student Records ===")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by ID")
        print("4. Update student")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all(students)
        elif choice == "3":
            search_by_id(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    main()