
import unittest
from complexit import ComplexIt


class ComplexTestCase(unittest.TestCase):
    """Tests for complexit.py."""

    def test_addition(self):
        a = ComplexIt(1, 2)
        b = ComplexIt(2, 2)
        c = ComplexIt(3, 4)

        self.assertEqual(a + b, c)
        self.assertNotEqual(a + b, 0)
        self.assertTrue(a + b == c)

    def test_subtraction(self):
        a = ComplexIt(3, 4)
        b = ComplexIt(1, 2)

        self.assertEqual(a - b, ComplexIt(2, 2))

    def test_multiplication(self):
        a = ComplexIt(1, 5)
        b = ComplexIt(3, 2)

        self.assertEqual(a * b, ComplexIt(-7, 17))

    def test_division(self):
        a = ComplexIt(1, 5)
        b = ComplexIt(3, 2)

        self.assertEqual(a / b, ComplexIt(1.0, 1.3))

    def test_negation(self):
        a = ComplexIt(1, 2)

        self.assertEqual(-a, ComplexIt(-1, -2))


if __name__ == '__main__':
    unittest.main()
