# Example: Operator Overloading in Python

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Overload the + operator
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    # Overload the * operator (scalar multiplication)
    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)

    # String representation for printing
    def __str__(self):
        return f"({self.x}, {self.y})"


# Using our Vector class
v1 = Vector(2, 3)
v2 = Vector(4, 5)

# Addition
v3 = v1 + v2
print("v1 + v2 =", v3)

# Scalar multiplication
v4 = v1 * 3
print("v1 * 3 =", v4)
