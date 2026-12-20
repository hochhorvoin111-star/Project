""" Practice 3: Rectangle Dimension Management """

class Rectangle:
    def __init__(self, length, width):
        self.__length = 1
        self.__width = 1
        self.set_length(length)   # reuse setters so validation applies
        self.set_width(width)

    # Getters
    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    # Setters with validation (must be positive)
    def set_length(self, length):
        if length <= 0:
            print("Error: Length must be positive.")
        else:
            self.__length = length

    def set_width(self, width):
        if width <= 0:
            print("Error: Width must be positive.")
        else:
            self.__width = width

    # A = L x W
    def area(self):
        return self.__length * self.__width

    # P = 2(L + W)
    def perimeter(self):
        return 2 * (self.__length + self.__width)

    def __str__(self):
        return (f"Length : {self.__length}\n"
                f"Width : {self.__width}\n"
                f"Area : {self.area()}\n"
                f"Perimeter : {self.perimeter()}")


# Create rectangles
r1 = Rectangle(10, 5)
r2 = Rectangle(7, 3)

print(r1)
print()
print(r2)

# Test validation
print("\n--- Testing validation ---")
r1.set_length(-4)                  # rejected
r1.set_width(0)                    # rejected
print("Length:", r1.get_length())  # still 10
print("Width:", r1.get_width())    # still 5

# Valid update
r1.set_length(12)
r1.set_width(6)
print("\nAfter valid update:")
print(r1)