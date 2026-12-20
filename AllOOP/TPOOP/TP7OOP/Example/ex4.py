""" Multilevel Inheritance """
class Animal:
    def __init__(self, sex):
        self.sex = sex

    def animal_type(self):
        return "Animal"


class Dog(Animal):
    def __init__(self, sex, have_owner):
        super().__init__(sex)
        self.have_owner = have_owner

    def bark(self):
        return "Woof! Woof!"


class Puppy(Dog):
    def __init__(self, sex, have_owner, weep):
        super().__init__(sex, have_owner)
        self.weep = weep

    def color(self):
        return "White"

puppy = Puppy("M", True, "Puppy whines")

print(puppy.animal_type())   # Animal
print(puppy.sex)             # M
print(puppy.bark())          # Woof! Woof!
print(puppy.have_owner)      # True
print(puppy.color())         # White
print(puppy.weep)            # Puppy whines