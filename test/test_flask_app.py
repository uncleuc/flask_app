import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app import app


class TestFlaskApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_area_page_loads(self):
        response = self.client.get('/area')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Area Calculator', response.data)

    def test_quadratic_page_loads(self):
        response = self.client.get('/quadratic')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Quadratic Solver', response.data)


if __name__ == '__main__':
    unittest.main()
