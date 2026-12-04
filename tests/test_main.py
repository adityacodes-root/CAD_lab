import unittest

from main import greet


class GreetTests(unittest.TestCase):
    def test_greet_uses_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")


if __name__ == "__main__":
    unittest.main()
