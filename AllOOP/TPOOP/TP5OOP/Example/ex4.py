"""
Exercise 4: Class Method and Static Method (Point2D)
Goal: use an instance method, a class method and a static method
inside one class.
"""

import math   # needed for the square root function


class Point2D:
    """A class that represents a point in 2D space."""

    # Class attribute: information shared by all points
    info = "This is a 2D point"

    def __init__(self, x, y):
        """Constructor: set the x and y coordinates."""
        self.x = x
        self.y = y

    def magnitude(self):
        """
        Instance method: distance from the origin (0, 0).
        Formula: d = sqrt(x^2 + y^2)
        """
        return round(math.sqrt(self.x ** 2 + self.y ** 2), 4)

    @classmethod
    def get_info(cls):
        """Class method: returns the class attribute 'info'."""
        return cls.info

    @staticmethod
    def point2d_def():
        """Static method: a utility. It does not need self or cls."""
        return "Two dimensional point of the form (x, y)"


# Create two Point2D objects
p1 = Point2D(2, 4)
p2 = Point2D(3, 4)

# Call the class method and the static method from the class
print(Point2D.get_info())
print(Point2D.point2d_def())
print()

# Display the coordinates and magnitude of each point
print(f"Point 1: ({p1.x}, {p1.y})")
print(f"Magnitude: {p1.magnitude()}")
print()
print(f"Point 2: ({p2.x}, {p2.y})")
print(f"Magnitude: {p2.magnitude()}")