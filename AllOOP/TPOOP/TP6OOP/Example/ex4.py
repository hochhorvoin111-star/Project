""" Data Validation and Exceptions """

class Person:
    def __init__(self, name, age):
        self.__name = name
        self.set_age(age)           # validate at creation too

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if new_age < 0:
            raise ValueError("Age must be positive.")
        self.__age = new_age


p = Person("Jerry", 25)

try:
    p.set_age(-5)
except ValueError as e:
    print("Error:", e)

print("Age is still:", p.get_age())

p.set_age(30)
print("Age after valid update:", p.get_age())