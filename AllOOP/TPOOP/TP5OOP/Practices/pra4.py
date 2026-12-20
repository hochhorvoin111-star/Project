"""
Practice 4: Employee Management
Goal: practice class methods, instance methods and class attributes.
"""

class Employee:
    """A class that represents an employee."""

    # Class attributes (shared by all employees)
    company = "ITC"
    employee_count = 0     # counts how many employees were created

    def __init__(self, name, position, salary):
        """Constructor: set the data and increase the employee count."""
        self.name = name
        self.position = position
        self.salary = salary
        Employee.employee_count += 1   # +1 each time an object is created

    def display_info(self):
        """Instance method: print the employee's information."""
        print(f"Employee : {self.name}")
        print(f"Position : {self.position}")
        print(f"Salary : {self.salary}")

    @classmethod
    def get_employee_count(cls):
        """Class method: return the total number of employees."""
        return cls.employee_count


# Create four employees
employees = [
    Employee("Visal", "Lecturer", 800),
    Employee("Dara", "Developer", 1000),
    Employee("Sokha", "Designer", 700),
    Employee("Rith", "Manager", 1200),
]

# Display the company and all employees
print(f"Company : {Employee.company}\n")
for e in employees:
    e.display_info()
    print()

# Display the total number of employees
print(f"Total Employees : {Employee.get_employee_count()}")