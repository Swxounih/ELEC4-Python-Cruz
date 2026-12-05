
# Armel Meinard Y. Cruz
# IV BSIT B
# p8_inheritance.py
# 12/6/2026


# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name} and I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print("\n--- STUDENT INFORMATION ---")
        print(f"Hello! I am {self.name}, {self.age} years old.")
        print(f"My Student ID is {self.student_id}.")
        print(f"I am taking {self.course}.")


class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    def introduce(self):
        print("\n--- TEACHER INFORMATION ---")
        print(f"Hello! I am {self.name}, {self.age} years old.")
        print(f"My Employee ID is {self.employee_id}.")
        print(f"I teach {self.subject}.")


# Create objects
student1 = Student("Armel Cruz",
                    21,
                    "2024-001", 
                    "BS Information Technology"
                    )

student2 = Student("John Santos",
                    20, 
                    "2024-002", 
                    "BS Computer Science")

teacher1 = Teacher("Mr. Anderson",
                    35,
                    "EMP-101",
                    "Programming")
teacher2 = Teacher("Ms. Garcia",
                    32,
                    "EMP-102",
                    "Database Management")


# Demonstrate Polymorphism
people = [student1, student2, teacher1, teacher2]

print("\n================================")
print("       PERSON LIST")
print("================================")
for person in people:
    person.introduce()
print("================================")

person1 = Person("Alice", 30)



# Explanation:
# Inheritance is demonstrated because Student and Teacher inherit the
# common attributes and methods of the Person parent class. 
# Both child classes use super().__init__() to initialize the name and age attributes.
# Polymorphism is demonstrated by placing Student and Teacher objects
# in one list and calling introduce() on each object. Although the same
# method is called, each class produces a different output.
