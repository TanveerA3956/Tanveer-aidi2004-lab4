import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Tanveer")
        self.assertIn("Tanveer", result)
        self.assertIn("AIDI 2004", result)

    def test_farewell(self):
        result = farewell("Tanveer")
        self.assertIn("Tanveer", result)

if __name__ == "__main__":
    unittest.main()