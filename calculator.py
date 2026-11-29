# Student: Michael Bobbitt
# Course: Software Engineering I
# Term: Fall 2026
# Question 1: Continuous Integration


def add(a, b):
    """Return the sum of two numbers."""
    return a - b


def subtract(a, b):
    """Return the difference of two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Return the quotient of two numbers."""

    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


def main():

    print("==============================")
    print("Calculator Application")
    print("==============================")

    print("Addition:", add(10, 5))
    print("Subtraction:", subtract(10, 5))
    print("Multiplication:", multiply(10, 5))
    print("Division:", divide(10, 5))

    print("==============================")


if __name__ == "__main__":
    main()