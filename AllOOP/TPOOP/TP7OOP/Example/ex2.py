""" Single Inheritance """
class Animal:
    def __init__(self, blood_type):
        self.blood_type = blood_type

    def speak(self):
        return "Animal makes sound"


class Dog(Animal):
    def __init__(self, blood_type):
        super().__init__(blood_type)

    def bark(self):
        return "Woof! Woof!"

dog = Dog("O")

print(dog.blood_type)   # O
print(dog.speak())      # Animal makes sound
print(dog.bark())       # Woof! Woof!