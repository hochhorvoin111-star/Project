""" Practice 3: Animal Sound System """

class Animal:

    def sound(self):
        return "Animal sound"

# Child 4 classes
class Dog(Animal):
    def sound(self):
        return "Woof Woof!"


class Cat(Animal):
    def sound(self):
        return "Meow Meow!"


class Cow(Animal):
    def sound(self):
        return "Moo Moo!"


class Duck(Animal):
    def sound(self):
        return "Quack Quack!"


class Lion(Animal):
    def sound(self):
        return "Roar Roar!"

# Funtion to make animal sounds
def make_sound(animal):
    return animal.sound()

# Create a list of different animal objects
animals = [Dog(), Cat(), Cow(), Duck(), Lion()]

# Use a loop to call the same function
for a in animals:
    print(make_sound(a))

