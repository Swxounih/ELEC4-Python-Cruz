# Armel Meinard Y. Cruz
# IV-BSIT-B
# Activity: P3 - Student Record Manager
# Date: November 28,2026


import os

students = []
student_set = set()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def add_student():
    name = input("Enter student name: ").strip()
    key = name.lower()

    if not name:
        print("Name cannot be empty.")
    elif key in student_set:
        print("Student already exists!")
    else:
        students.append(name)
        student_set.add(key)
        print(f"{name} added successfully!")


def remove_student():
    name = input("Enter student name to remove: ").strip()
    key = name.lower()

    if key in student_set:
        for student in students:
            if student.lower() == key:
                students.remove(student)
                break

        student_set.remove(key)
        print(f"{name} removed successfully!")
    else:
        print("Student not found.")


def search_student():
    keyword = input("Enter name to search: ").strip().lower()
    results = [student for student in students if keyword in student.lower()]

    if results:
        for i, student in enumerate(results, 1):
            print(f"{i}. {student}")
        print(f"Matches found: {len(results)}")
    else:
        print("No matching student found.")


def display_students():
    if not students:
        print("No students in the record.")
        return

    for i, student in enumerate(sorted(students, key=str.lower), 1):
        print(f"{i:02d}. {student}")

    print(f"\nTotal students: {len(students)}")


def main():
    while True:
        clear_screen()
        print("=" * 40)
        print("       STUDENT RECORD MANAGER")
        print("=" * 40)
        print("[1] Add Student")
        print("[2] Remove Student")
        print("[3] Search Student")
        print("[4] Display All Students")
        print("[5] Exit")

        choice = input("\nSelect an option: ")

        clear_screen()

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Thank you for using the Student Record Manager!")
            break
        else:
            print("Invalid choice.")

        if choice != "5":
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()


# A list stores student names and preserves their original spelling.
# A set stores normalized names to prevent duplicate entries.
# Lists are used for displaying, sorting, searching, and removing records.
# Sets are used for fast duplicate checking.
