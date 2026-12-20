""" Practice 1: Employee Salary Management """

class Employee:
    def __init__(self, name, position, salary):
        self.__name = name
        self.__position = position
        self.__salary = 0
        self.set_salary(salary)   # reuse the setter so validation applies

    # Getters
    def get_name(self):
        return self.__name

    def get_position(self):
        return self.__position

    def get_salary(self):
        return self.__salary

    # Setter with validation
    def set_salary(self, salary):
        if salary < 0:
            print("Error: Salary cannot be negative.")
        else:
            self.__salary = salary

    def display_info(self):
        print(f"Employee Name : {self.__name}")
        print(f"Position : {self.__position}")
        print(f"Salary : {self.__salary}")

    def __str__(self):
        return (f"Employee Name : {self.__name}\n"
                f"Position : {self.__position}\n"
                f"Salary : {self.__salary}")


# Create three employees
emp1 = Employee("Visal", "Lecturer", 800)
emp2 = Employee("Dara", "Developer", 1000)
emp3 = Employee("Sokha", "Designer", 900)

# Display using display_info()
emp1.display_info()
print()
emp2.display_info()
print()

# Display using __str__()
print(emp3)

# Test salary validation
print()
emp1.set_salary(-500)        # rejected
print("Salary after invalid update:", emp1.get_salary())   # still 800
emp1.set_salary(1200)        # accepted
print("Salary after valid update:", emp1.get_salary())     # 1200