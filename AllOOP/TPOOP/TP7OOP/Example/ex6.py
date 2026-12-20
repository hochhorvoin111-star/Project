""" Using super() with Method Overriding """
class Animal:
    def speak(self):
        return "Animal makes a sound"


class Dog(Animal):
    def speak(self):
        parent_message = super().speak()
        return parent_message + " and Dog barks!"


dog = Dog()

print(dog.speak())   # Animal makes a sound and Dog barks!