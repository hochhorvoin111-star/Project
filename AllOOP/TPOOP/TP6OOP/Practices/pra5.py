""" Practice 5: Course Registration System """

class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []          # private list, starts empty

    # Getters
    def get_course_name(self):
        return self.__course_name

    def get_course_code(self):
        return self.__course_code

    def get_students(self):
        return list(self.__students)  # return a copy to protect the private list

    # Add a student (no duplicates)
    def add_student(self, name):
        if name in self.__students:
            print(f"Error: {name} is already registered.")
        else:
            self.__students.append(name)

    # Remove a student
    def remove_student(self, name):
        if name in self.__students:
            self.__students.remove(name)
        else:
            print(f"Error: {name} is not registered in this course.")

    # Number of students
    def student_count(self):
        return len(self.__students)

    # Display course info and students
    def display_students(self):
        print(f"Course : {self.__course_name}")
        print(f"Course Code : {self.__course_code}")
        print()
        print("Registered Students :")
        for i, student in enumerate(self.__students, start=1):
            print(f"{i}. {student}")
        print()
        print(f"Total Students : {self.student_count()}")


# Create the course
course = Course("Advanced Programming", "APDS -06")

# Add five students
course.add_student("Visal")
course.add_student("Dara")
course.add_student("Sna")
course.add_student("Lina")
course.add_student("Vanna")

# Matches the expected output
course.display_students()

# Additional tests
print("\n--- Testing validation ---")
course.add_student("Dara")        # duplicate, rejected
course.remove_student("Sna")      # removed
course.remove_student("Bopha")    # not registered, rejected
print()
course.display_students()