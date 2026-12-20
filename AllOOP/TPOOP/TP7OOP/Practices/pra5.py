""" Practice 5: Shape Calculation System """
import math

class Shape:
    def area(self):
        return 0                              # generic shape has no formula


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):                           # override
        return self.length * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):                           # override
        return math.pi * self.radius ** 2


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):                           # override
        return 0.5 * self.base * self.height


# Create objects
rect = Rectangle(10, 5)
circle = Circle(5)
triangle = Triangle(8, 6)

# Calculate and display all areas
print(f"Rectangle Area : {rect.area()}")
print(f"Circle Area : {circle.area():.2f}")
print(f"Triangle Area : {triangle.area():.0f}")