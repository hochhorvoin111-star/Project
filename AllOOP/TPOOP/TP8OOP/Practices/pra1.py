""" Practice 1: Geometric Shape System """

from abc import ABC, abstractmethod
import math

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14159 * self.radius

class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(Shape):

    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def perimeter(self):
        return self.a + self.b + self.c

    def area(self):
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.a) * (s - self.c))
    
# Create one object from each child class
circle = Circle(5)
rectangle = Rectangle(6, 4)
triangle = Triangle(3, 4, 5)

# Display the results
print("Circle")
print("  Area:", circle.area())
print("  Perimeter:", circle.perimeter())

print("Rectangle")
print("  Area:", rectangle.area())
print("  Perimeter:", rectangle.perimeter())

print("Triangle")
print("  Area:", triangle.area())
print("  Perimeter:", triangle.perimeter())
