"""
Exercise 3: Instance Methods and Class Methods (Dog)
Goal: learn how to write and call an instance method (uses self)
and a class method (uses cls).
"""

class Dog:
    """A class that represents a dog."""

    # Class attribute shared by all dogs
    species = "Canine"

    def __init__(self, name, color):
        """Constructor: set the name and color of the dog."""
        self.name = name
        self.color = color

    def bark(self):
        """Instance method: works with the data of ONE dog (self)."""
        return f"{self.name} barks : Woof! Woof!"

    @classmethod
    def get_species(cls):
        """Class method: works with class data (cls), not one object."""
        return cls.species


# Create two Dog objects
dog1 = Dog("Jerry", "Black")
dog2 = Dog("JoJo", "White")

# Call instance attributes and the instance method
print(f"Dog Name : {dog1.name}")
print(f"Dog Color : {dog1.color}")
print(dog1.bark())
print()

# A class method can be called from an object OR from the class
print(f"Dog Species : {dog1.get_species()}")   # called from an object
print(f"Dog Species : {Dog.get_species()}")    # called from the class