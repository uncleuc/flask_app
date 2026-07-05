import math


def rectangle(length, width):
    """
    Calculate the area of a rectangle.
    """
    if length < 0 or width < 0:
        raise ValueError("Length and width must be non-negative")
    return length * width

def square(side):
    """
    Calculate the area of a square.
    """
    if side < 0:
        raise ValueError("Side length must be non-negative")
    return side ** 2


def triangle(base, height):
    """
    Calculate the area of a triangle.
    """
    if base < 0 or height < 0:
        raise ValueError("Base and height must be non-negative")
    return (base * height) / 2


def circle(radius):
    """
    Calculate the area of a circle.
    """
    if radius < 0:
        raise ValueError("Radius must be non-negative")
    return math.pi * (radius ** 2)
