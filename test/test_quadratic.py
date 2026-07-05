import unittest
import sys
from pathlib import Path

# Add the parent directory to the path so we can import quadratic
sys.path.insert(0, str(Path(__file__).parent.parent))

from calculator.quadratic import solve


class TestQuadratic(unittest.TestCase):
    """Test cases for quadratic equation solver"""
    
    def test_two_real_solutions(self):
        """Test quadratic equation with two real solutions"""
        # x² - 5x + 6 = 0 => (x-2)(x-3) = 0 => x = 2, 3
        result = solve(1, -5, 6)
        self.assertIsNotNone(result)
        self.assertEqual(result, (3, 2))
    
    def test_two_real_solutions_reversed_order(self):
        """Test that the two solutions are returned correctly"""
        # 2x² - 8x + 6 = 0 => x = 3, 1
        result = solve(2, -8, 6)
        self.assertIsNotNone(result)
        x1, x2 = result
        self.assertAlmostEqual(x1, 3)
        self.assertAlmostEqual(x2, 1)
    
    def test_one_solution_discriminant_zero(self):
        """Test quadratic equation with one solution (discriminant = 0)"""
        # x² - 2x + 1 = 0 => (x-1)² = 0 => x = 1
        result = solve(1, -2, 1)
        self.assertIsNotNone(result)
        self.assertEqual(result, (1, 1))
    
    def test_no_real_solutions_negative_discriminant(self):
        """Test quadratic equation with no real solutions"""
        # x² + 1 = 0 => discriminant < 0
        result = solve(1, 0, 1)
        self.assertIsNone(result)
    
    def test_negative_coefficient_a(self):
        """Test quadratic equation with negative coefficient a"""
        # -x² + 5x - 6 = 0 => x = 2, 3
        result = solve(-1, 5, -6)
        self.assertIsNotNone(result)
        x1, x2 = result
        self.assertAlmostEqual(x1, 2)
        self.assertAlmostEqual(x2, 3)
    
    def test_decimal_coefficients(self):
        """Test quadratic equation with decimal coefficients"""
        # 0.5x² - x - 1.5 = 0 => x = 3, -1
        result = solve(0.5, -1, -1.5)
        self.assertIsNotNone(result)
        x1, x2 = result
        self.assertAlmostEqual(x1, 3)
        self.assertAlmostEqual(x2, -1)
    
    def test_large_coefficients(self):
        """Test quadratic equation with large coefficients"""
        # 100x² - 200x + 75 = 0
        result = solve(100, -200, 75)
        self.assertIsNotNone(result)
        x1, x2 = result
        self.assertAlmostEqual(x1, 1.5, places=5)
        self.assertAlmostEqual(x2, 0.5, places=5)
    
    def test_zero_coefficient_b(self):
        """Test quadratic equation with b = 0"""
        # x² - 4 = 0 => x = 2, -2
        result = solve(1, 0, -4)
        self.assertIsNotNone(result)
        x1, x2 = result
        self.assertAlmostEqual(x1, 2)
        self.assertAlmostEqual(x2, -2)
    
    def test_zero_coefficient_c(self):
        """Test quadratic equation with c = 0"""
        # x² - 5x = 0 => x(x-5) = 0 => x = 0, 5
        result = solve(1, -5, 0)
        self.assertIsNotNone(result)
        x1, x2 = result
        self.assertAlmostEqual(x1, 5)
        self.assertAlmostEqual(x2, 0)
    
    def test_coefficient_a_zero_raises_error(self):
        """Test that a = 0 raises ValueError"""
        with self.assertRaises(ValueError):
            solve(0, 5, 6)
    
    def test_all_positive_coefficients(self):
        """Test quadratic with all positive coefficients"""
        # x² + 2x + 5 = 0 => discriminant < 0
        result = solve(1, 2, 5)
        self.assertIsNone(result)
    
    def test_negative_solutions(self):
        """Test quadratic equation resulting in negative solutions"""
        # x² + 5x + 6 = 0 => x = -2, -3
        result = solve(1, 5, 6)
        self.assertIsNotNone(result)
        x1, x2 = result
        self.assertAlmostEqual(x1, -2)
        self.assertAlmostEqual(x2, -3)


if __name__ == '__main__':
    unittest.main()
