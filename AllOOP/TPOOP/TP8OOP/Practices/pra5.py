""" Practice 5: Vector Mathematics """

class Vector2D:

    # Initialize attributes
    def __init__(self, x, y):
        self.x = x 
        self.y = y

    # Display vector using print()
    def __str__(self):
        return f"({self.x}, {self.y})"

    # Add two vectors
    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    # Subtract two vectors
    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    # Multiply a vector by a scalar
    def __mul__(self, scalar):
        return Vector2D(self.x * scalar, self.y * scalar)


# Create vector object
v1 = Vector2D(2, 3)
v2 = Vector2D(4, 5)

# Display the vector result
print("v1 =", v1)
print("v2 =", v2)

print("v1 + v2 =", v1 + v2)
print("v1 - v2 =", v1 - v2)
print("v1 * 2 =", v1 * 2)
