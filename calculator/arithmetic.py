"""
Create a function that performs basic arithmetic operations such as addition, subtraction, multiplication, and division.
Arithmetic operations for the calculator.
"""

# Addition
def add(a, b):
    """Return the sum of a and b."""
    return a + b

# Subtraction
def subtract(a, b):
    """Return the difference of a and b."""
    return a - b

# Multiplication
def multiply(a, b):
    """Return the product of a and b."""
    return a * b

# Division
def divide(a, b):
    """Return the quotient of a and b."""
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a / b