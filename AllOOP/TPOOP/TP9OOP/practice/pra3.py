
"""Student class: stores student information."""
class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name


"""Teacher class: stores teacher information."""
class Teacher:
    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name


"""Course class: manages a teacher and multiple students."""
class Course:
    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code

        # One course can have one teacher
        self.teacher = None

        # One course can have multiple students
        self.students = []

    def assign_teacher(self, teacher):
        """Assign a Teacher object to this course."""
        self.teacher = teacher
        print(f"{teacher.name} assigned to {self.course_name}.")

    def enroll_student(self, student):
        """Add a Student object to this course."""
        self.students.append(student)
        print(f"{student.name} enrolled in {self.course_name}.")

    def show_course_information(self):
        """Display course, teacher, and student information."""
        print("\n===== COURSE INFORMATION =====")

        print("Course:", self.course_name)
        print("Course Code:", self.course_code)

        # Check whether a teacher has been assigned
        if self.teacher is not None:
            print("Teacher:", self.teacher.name)
        else:
            print("Teacher: Not assigned")

        print("\nStudents:")

        # Display all students in this course
        for student in self.students:
            print(f"- {student.student_id}: {student.name}")

        print("Total Students:", len(self.students))


"""University class: manages multiple Course objects."""
class University:
    def __init__(self, name):
        self.name = name

        # Create an empty list of courses
        self.courses = []

    def add_course(self, course):
        """Add a Course object to the university."""
        self.courses.append(course)
        print(f"{course.course_name} added to {self.name}.")

    def show_all_courses(self):
        """Display all courses managed by the university."""
        print(f"\n===== {self.name} COURSES =====")

        for course in self.courses:
            print(f"{course.course_code}: {course.course_name}")


# 1. Create Student objects
s1 = Student("S001", "Dara")
s2 = Student("S002", "Sokha")
s3 = Student("S003", "Vanna")


# 2. Create Teacher objects
t1 = Teacher("T001", "Visal")
t2 = Teacher("T002", "Malis")


# 3. Create Course objects
course1 = Course("Python Programming", "CS101")
course2 = Course("Data Science", "DS201")


# 4. Assign teachers to courses
course1.assign_teacher(t1)
course2.assign_teacher(t2)


# 5. Enroll students in courses
course1.enroll_student(s1)
course1.enroll_student(s2)

course2.enroll_student(s3)


# 6. Display course information
course1.show_course_information()
course2.show_course_information()


# 7. Create a University object
university = University("Institute of Technology of Cambodia")


# 8. Add courses to the university
university.add_course(course1)
university.add_course(course2)


# 9. Display all university courses
university.show_all_courses()
