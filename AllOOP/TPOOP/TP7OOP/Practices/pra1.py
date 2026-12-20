""" Practice 1: Employee Management System """

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Employee : {self.name}")
        print(f"Salary : {self.salary}")


class Manager(Employee):
    def __init__(self, name, salary, department):
        super().__init__(name, salary)       # reuse the parent's setup
        self.department = department

    def display_info(self):                  # override
        super().display_info()               # print name and salary
        print(f"Department : {self.department}")


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def display_info(self):                  # override
        super().display_info()
        print(f"Programming Language : {self.programming_language}")


# Create objects and display their information
m = Manager("Visal", 1500, "Data Science")
d = Developer("Dara", 1200, "Python")

m.display_info()
print()
d.display_info()