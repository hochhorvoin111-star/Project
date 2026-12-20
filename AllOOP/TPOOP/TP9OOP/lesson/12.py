"""
Example: Teacher and Student
Concept: Association

A Teacher and a Student are independent objects.
They can exist separately but interact with each other.
"""


# Create a Student class
class Student:

    def __init__(self, name):
        """Initialize a Student object."""

        self.name = name  # Store student's name


# Create a Teacher class
class Teacher:

    def __init__(self, name):
        """Initialize a Teacher object."""

        self.name = name  # Store teacher's name

    def teach(self, student):
        """Teacher interacts with a Student object."""

        return f"{self.name} teaches {student.name}"


# Create a Student object
student = Student("Dara")

# Create a Teacher object
teacher = Teacher("Visal")


# Teacher teaches the Student
print(teacher.teach(student))