""" Example2:UniversityManagementSystem """


# Create a Student class
class Student:
    def __init__(self, student_id, name):
        # Store student information
        self.student_id = student_id
        self.name = name


# Create a Course class
class Course:
    def __init__(self, course_name):
        # Store the course name
        self.course_name = course_name

        # Create an empty list to store Student objects
        self.students = []

    def enroll(self, student):
        # Add a Student object to the students list
        self.students.append(student)

    def show_students(self):
        # Display the course name
        print("Course:", self.course_name)

        # Loop through all students in the list
        for student in self.students:
            print(student.student_id, student.name)


# Create Student objects
s1 = Student("S001", "Dara")
s2 = Student("S002", "Sokha")

# Create a Course object
course = Course("Object-Oriented Programming")

# Enroll students in the course
course.enroll(s1)
course.enroll(s2)

# Display all enrolled students
course.show_students()