import math


def solve(a, b, c):
    """
    Solve a quadratic equation using the quadratic formula.
    
    The quadratic formula: x = (-b ± √(b² - 4ac)) / 2a
    
    Args:
        a: Coefficient of x²
        b: Coefficient of x
        c: Constant term
    
    Returns:
        A tuple with two solutions (x1, x2)
        If there's one solution (discriminant = 0), returns (x, x)
        If there are no real solutions (discriminant < 0), returns None
    
    Raises:
        ValueError: If a is zero (not a quadratic equation)
    """
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero for a quadratic equation")
    
    discriminant = (b ** 2) - (4 * a * c)
    
    if discriminant < 0:
        return None
    elif discriminant == 0:
        x = -b / (2 * a)
        return (x, x)
    else:
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return (x1, x2)
