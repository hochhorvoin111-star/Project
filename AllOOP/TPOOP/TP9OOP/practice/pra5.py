
"""Employee class: stores employee information."""
class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary


"""Department class: manages multiple Employee objects."""
class Department:
    def __init__(self, department_name):
        self.department_name = department_name

        # Create an empty list for employees
        self.employees = []

    def add_employee(self, employee):
        """Add an Employee object to the department."""
        self.employees.append(employee)
        print(f"{employee.name} added to {self.department_name}.")

    def remove_employee(self, employee_id):
        """Remove an employee using their ID."""
        for employee in self.employees:
            if employee.employee_id == employee_id:
                self.employees.remove(employee)
                print(f"{employee.name} removed from {self.department_name}.")
                return

        print("Employee not found.")

    def calculate_total_salary(self):
        """Calculate the total salary of all employees."""
        total = 0

        for employee in self.employees:
            total += employee.salary

        return total

    def find_employee(self, employee_id):
        """Find an employee using their ID."""
        for employee in self.employees:
            if employee.employee_id == employee_id:
                return employee

        return None


"""Company class: manages multiple Department objects."""
class Company:
    def __init__(self, company_name):
        self.company_name = company_name

        # Create an empty list for departments
        self.departments = []

    def add_department(self, department):
        """Add a Department object to the company."""
        self.departments.append(department)
        print(f"{department.department_name} added to {self.company_name}.")

    def show_departments(self):
        """Display all departments."""
        print(f"\n===== {self.company_name} =====")

        for department in self.departments:
            print("-", department.department_name)


# 1. Create Employee objects
e1 = Employee("E001", "Dara", 800)
e2 = Employee("E002", "Sokha", 1000)
e3 = Employee("E003", "Vanna", 1200)
e4 = Employee("E004", "Malis", 900)


# 2. Create Department objects
it_department = Department("IT Department")
hr_department = Department("HR Department")


# 3. Add employees to departments
it_department.add_employee(e1)
it_department.add_employee(e2)

hr_department.add_employee(e3)
hr_department.add_employee(e4)


# 4. Calculate total salary
print("\nIT Total Salary: $", it_department.calculate_total_salary())
print("HR Total Salary: $", hr_department.calculate_total_salary())


# 5. Find an employee
employee = it_department.find_employee("E001")

if employee is not None:
    print("\nEmployee Found:")
    print("ID:", employee.employee_id)
    print("Name:", employee.name)
    print("Salary: $", employee.salary)
else:
    print("\nEmployee not found.")


# 6. Remove an employee
it_department.remove_employee("E002")


# 7. Calculate salary again
print("\nIT Total Salary After Removal: $",
      it_department.calculate_total_salary())


# 8. Create a Company object
company = Company("ABC Company")


# 9. Add departments to the company
company.add_department(it_department)
company.add_department(hr_department)


# 10. Display all departments
company.show_departments()
