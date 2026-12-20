"""
Exercise 2: Instance and Class Attributes (Dog)
Goal: understand the difference between an instance attribute
(different for each object) and a class attribute (shared by all objects).
"""

class Dog:
    """A class that represents a dog."""

    # Class attribute: shared by ALL Dog objects
    species = "Canine"

    def __init__(self, name, kind):
        """Constructor: set the name and kind of the dog."""
        self.name = name   # instance attribute: belongs to this dog only
        self.kind = kind   # instance attribute: the breed of this dog


# Create three Dog objects
dog1 = Dog("Jerry", "Golden Retriever")
dog2 = Dog("JoJo", "Pomeranian")
dog3 = Dog("Max", "German Shepherd")

# Display species (class attribute), name and kind (instance attributes)
for dog in (dog1, dog2, dog3):
    print(f"Species: {dog.species} | Name: {dog.name} | Kind: {dog.kind}")

# Modify the name of ONE dog
dog1.name = "Buddy"

# Only dog1 changes. dog2 and dog3 keep their own names
print("\nAfter changing dog1.name:")
for dog in (dog1, dog2, dog3):
    print(f"Species: {dog.species} | Name: {dog.name} | Kind: {dog.kind}")