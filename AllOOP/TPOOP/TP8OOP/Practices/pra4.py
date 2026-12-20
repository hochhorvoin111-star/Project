""" ractice 4: Student Information System """

class Student:
    # 1. Intialize student information.
    def __init__(self, name, student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades 

    # 2. Display student information using print()
    def __str__(self):
        return f"Name: {self.name}, Student ID: {self.student_id}, Grades: {self.grades}"

    # 3. Return the number of grades using len()
    def __len__(self):
        return len(self.grades)

    # 4. Calculate the average grade.
    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    # 5. Display the student object using repr()
    def __repr__(self):
        return f"Student(name='{self.name}', student_id='{self.student_id}', grades={self.grades})"

    
# Create a Student object
student1 = Student("Lyta", "e20240738",[90, 89, 88, 81])

# Display student information
print(student1)

# Display number of grades
print("Number of grades:", len(student1))

# Calculate average grade
print("Average grades:", student1.average())

# Display object representation
print(repr(student1))