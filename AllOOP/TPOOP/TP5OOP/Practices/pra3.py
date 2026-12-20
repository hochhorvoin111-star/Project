"""
Practice 3: Rectangle Calculator
Goal: practice instance methods and static methods.
Formulas:
  Area      A = length x width
  Perimeter P = 2 x (length + width)
"""

class Rectangle:
    """A class that represents a rectangle."""

    def __init__(self, width, length):
        """Constructor: check the size first, then save it."""
        # Use the static method to check that both sizes are positive
        if not Rectangle.is_valid(width, length):
            raise ValueError("Width and length must be positive.")
        self.width = width
        self.length = length

    def area(self):
        """Instance method: return the area."""
        return self.length * self.width

    def perimeter(self):
        """Instance method: return the perimeter."""
        return 2 * (self.length + self.width)

    @staticmethod
    def is_valid(width, length):
        """Static method: True if both width and length are positive."""
        return width > 0 and length > 0


# Create three Rectangle objects
rects = [Rectangle(5, 10), Rectangle(3, 4), Rectangle(7, 7)]

# Display length, width, area and perimeter of each rectangle
for i, r in enumerate(rects, start=1):
    print(f"Rectangle {i}")
    print(f"Length : {r.length}")
    print(f"Width : {r.width}")
    print(f"Area : {r.area()}")
    print(f"Perimeter : {r.perimeter()}")
    print()

# Test the static method with a bad value
print("Is (-2, 5) valid?", Rectangle.is_valid(-2, 5))