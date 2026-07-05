import unittest
import math
import sys
from pathlib import Path

# Add the parent directory to the path so we can import area
sys.path.insert(0, str(Path(__file__).parent.parent))

from calculator.area import rectangle, square, triangle, circle


class TestArea(unittest.TestCase):
    """Test cases for area calculation functions"""
    
    # Rectangle tests
    def test_rectangle_basic(self):
        """Test basic rectangle area calculation"""
        self.assertEqual(rectangle(5, 4), 20)
    
    def test_rectangle_with_decimals(self):
        """Test rectangle area with decimal values"""
        self.assertAlmostEqual(rectangle(5.5, 2.5), 13.75)
    
    def test_rectangle_large_numbers(self):
        """Test rectangle area with large numbers"""
        self.assertEqual(rectangle(1000, 500), 500000)
    
    def test_rectangle_zero_dimensions(self):
        """Test rectangle with zero dimensions"""
        self.assertEqual(rectangle(0, 5), 0)
        self.assertEqual(rectangle(5, 0), 0)
    
    def test_rectangle_negative_length(self):
        """Test rectangle with negative length raises error"""
        with self.assertRaises(ValueError):
            rectangle(-5, 4)
    
    def test_rectangle_negative_width(self):
        """Test rectangle with negative width raises error"""
        with self.assertRaises(ValueError):
            rectangle(5, -4)
    
    # Square tests
    def test_square_basic(self):
        """Test basic square area calculation"""
        self.assertEqual(square(5), 25)
    
    def test_square_with_decimals(self):
        """Test square area with decimal values"""
        self.assertAlmostEqual(square(2.5), 6.25)
    
    def test_square_large_number(self):
        """Test square area with large number"""
        self.assertEqual(square(100), 10000)
    
    def test_square_zero(self):
        """Test square with zero side"""
        self.assertEqual(square(0), 0)
    
    def test_square_negative(self):
        """Test square with negative side raises error"""
        with self.assertRaises(ValueError):
            square(-5)
    
    # Triangle tests
    def test_triangle_basic(self):
        """Test basic triangle area calculation"""
        self.assertEqual(triangle(10, 5), 25)
    
    def test_triangle_with_decimals(self):
        """Test triangle area with decimal values"""
        self.assertAlmostEqual(triangle(5.5, 2.5), 6.875)
    
    def test_triangle_zero_base(self):
        """Test triangle with zero base"""
        self.assertEqual(triangle(0, 5), 0)
    
    def test_triangle_zero_height(self):
        """Test triangle with zero height"""
        self.assertEqual(triangle(5, 0), 0)
    
    def test_triangle_negative_base(self):
        """Test triangle with negative base raises error"""
        with self.assertRaises(ValueError):
            triangle(-10, 5)
    
    def test_triangle_negative_height(self):
        """Test triangle with negative height raises error"""
        with self.assertRaises(ValueError):
            triangle(10, -5)
    
    # Circle tests
    def test_circle_basic(self):
        """Test basic circle area calculation"""
        self.assertAlmostEqual(circle(1), math.pi)
    
    def test_circle_radius_5(self):
        """Test circle area with radius 5"""
        self.assertAlmostEqual(circle(5), math.pi * 25)
    
    def test_circle_radius_10(self):
        """Test circle area with radius 10"""
        self.assertAlmostEqual(circle(10), math.pi * 100)
    
    def test_circle_with_decimals(self):
        """Test circle area with decimal radius"""
        self.assertAlmostEqual(circle(2.5), math.pi * 6.25)
    
    def test_circle_zero_radius(self):
        """Test circle with zero radius"""
        self.assertAlmostEqual(circle(0), 0)
    
    def test_circle_negative_radius(self):
        """Test circle with negative radius raises error"""
        with self.assertRaises(ValueError):
            circle(-5)


if __name__ == '__main__':
    unittest.main()
