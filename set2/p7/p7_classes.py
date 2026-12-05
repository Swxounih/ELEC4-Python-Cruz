
# Armel Meinard Y. Cruz
# IV BSIT B
# p7_classes.py
# 12/5/2026

import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.__grade = grade

    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.__grade}")

    def update_info(self, name, age):
        self.name = name
        self.age = age

    def get_grade(self):
        return self.__grade

    def update_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade! Enter a grade from 0 to 100.")


class Subject:
    def __init__(self, code, subject_name):
        self.code = code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.code} - {self.subject_name}")


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_section(self):
        print("\n+++++ SECTION INFORMATION +++++")
        print(f"\nSection: {self.section_name}")
        print(f"Subject: {self.subject.subject_name}")
        print("\n+++++ STUDENT LIST +++++")
        if not self.students:
            print("No students enrolled.")
        else:
            for student in self.students:
                print("\n--------------------")
                student.display_info()
            print("--------------------")

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None


# Create subject and section
subject1 = Subject("IT101", "Introduction to Programming")
section1 = Section("IV BSIT B", subject1)


# Create initial student objects
student1 = Student("2024-001", "Armel Cruz", 21, 95)
student2 = Student("2024-002", "John Santos", 21, 88)
student3 = Student("2024-003", "Mark Reyes", 20, 90)

# Add students to section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)


# Main Menu
while True:
    print("\n================================")
    print("       SCHOOL MANAGEMENT")
    print("================================")
    print("1. Display Section Information")
    print("2. Add New Student")
    print("3. Update Student Information")
    print("4. Update Student Grade")
    print("5. Display Subject Information")
    print("6. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        clear_screen()
        section1.display_section()
        
    elif choice == "2":
        clear_screen()
        print("\n+++++ ADD NEW STUDENT +++++")
        print("Enter the details of the new student:")
        student_id = input("Enter Student ID: ")

        if section1.find_student(student_id):
            print("Student ID already exists!")
            continue

        name = input("Enter Student Name: ")

        try:
            age = int(input("Enter Student Age: "))
            grade = float(input("Enter Student Grade: "))

            if age <= 0:
                print("Invalid age!")
                continue

            if not 0 <= grade <= 100:
                print("Invalid grade! Enter 0 to 100.")
                continue

            new_student = Student(student_id, name, age, grade)
            section1.add_student(new_student)

            print("Student added successfully!")

        except ValueError:
            print("Invalid input! Please enter numbers for age and grade.")

    elif choice == "3":
        print("\n+++++ UPDATE STUDENT INFORMATION +++++")
        clear_screen()
        section1.display_section()
        print("="*30)
        print("\nEnter the Student ID of the student you want to update:")
        student_id = input("Enter Student ID: ")
        student = section1.find_student(student_id)

        if student:
            name = input("Enter New Name: ")

            try:
                age = int(input("Enter New Age: "))

                if age <= 0:
                    print("Invalid age!")
                    continue

                student.update_info(name, age)
                print("="*30)
                print("\nStudent information updated successfully!")
                student.display_info()

            except ValueError:
                print("Invalid age! Please enter a number.")

        else:
            print("Student not found!")
        

    elif choice == "4":
        clear_screen()
        section1.display_section()
        print("="*30)
        print("\n+++++ UPDATE STUDENT GRADE +++++")
        print("Enter the Student ID of the student whose grade you want to update:")
        student_id = input("Enter Student ID: ")
        student = section1.find_student(student_id)

        if student:
            try:
                new_grade = float(input("Enter New Grade: "))
                print("="*30)
                student.update_grade(new_grade)
                student.display_info()

            except ValueError:
                print("Invalid input! Please enter a number.")

        else:
            print("Student not found!")

    elif choice == "5":
       
        clear_screen()
        print("\n+++++ SUBJECT INFORMATION +++++")
        subject1.display_subject()

    elif choice == "6":
        print("\nThank you for using the School Management System!")
        break

    else:
        print("Invalid choice! Please select from 1 to 6.")
