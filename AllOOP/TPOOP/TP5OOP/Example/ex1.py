"""
Exercise 1: Create Classes and Objects (Car)
Goal: learn how to define a class, create objects,
and set instance attributes with __init__().
"""

class Car:
    """A class that represents a car."""

    def __init__(self, make, model):
        """Constructor: runs automatically when a Car object is created."""
        self.make = make      # instance attribute: brand of the car
        self.model = model    # instance attribute: model of the car


# Create three Car objects
car1 = Car("Lexus", "RX350")
car2 = Car("Toyota", "Camry")
car3 = Car("Ford", "Mustang")

# Display the information of each car
print(f"Car 1: {car1.make} - {car1.model}")
print(f"Car 2: {car2.make} - {car2.model}")
print(f"Car 3: {car3.make} - {car3.model}")