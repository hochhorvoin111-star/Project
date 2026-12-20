"""
Practice 1: Student Information System
Goal: practice classes, objects, constructors and instance methods.
"""

class Student:
    """A class that represents a student."""

    def __init__(self, name, age, student_id):
        """Constructor: set the name, age and ID of the student."""
        self.name = name
        self.age = age
        self.student_id = student_id

    def details(self):
        """Instance method: print the student's information."""
        print(f"Student Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Student ID : {self.student_id}")

    def is_adult(self):
        """Instance method: return True if the student is 18 or older."""
        return self.age >= 18


# Create three student objects
students = [
    Student("Visal", 22, "ST001"),
    Student("Dara", 17, "ST002"),
    Student("Sokha", 20, "ST003"),
]

# Display the information of each student
for s in students:
    s.details()
    # If is_adult() is True print "Yes", otherwise print "No"
    print(f"Adult : {'Yes' if s.is_adult() else 'No'}")
    print()