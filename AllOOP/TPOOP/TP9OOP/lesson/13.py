"""
Example: Department and Teacher
Concept: Aggregation

A Department contains references to Teacher objects.
Teachers can exist independently of the Department.
"""


# Create a Teacher class
class Teacher:

    def __init__(self, name):
        """Initialize a Teacher object."""

        self.name = name  # Store teacher's name


# Create a Department class
class Department:

    def __init__(self, name):
        """Initialize a Department object."""

        self.name = name       # Store department name
        self.teachers = []     # Empty list to store Teacher objects

    def add_teacher(self, teacher):
        """Add a Teacher object to the Department."""

        self.teachers.append(teacher)  # Add teacher to the list

    def show_teachers(self):
        """Display all teachers in the Department."""

        # Loop through all Teacher objects
        for teacher in self.teachers:
            print(teacher.name)


# Create independent Teacher objects
t1 = Teacher("Visal")
t2 = Teacher("Dara")


# Create a Department object
department = Department("Applied Mathematics")


# Add Teacher objects to the Department
department.add_teacher(t1)
department.add_teacher(t2)


# Display all teachers
department.show_teachers()