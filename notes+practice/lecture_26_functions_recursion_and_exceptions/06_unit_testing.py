import unittest


def calculate_average(numbers):
    if len(numbers) == 0:
        raise ValueError("Cannot calculate average of an empty list.")
    return sum(numbers) / len(numbers)


class TestCalculateAverage(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(calculate_average([1, 2, 3, 4, 5]), 3.0)

    def test_negative_numbers(self):
        self.assertEqual(calculate_average([-1, -2, -3, -4, -5]), -3.0)

    def test_mixed_positive_and_negative_numbers(self):
        self.assertEqual(calculate_average([-2, -1, 0, 1, 2]), 0.0)

    def test_empty_list_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_average([])


if __name__ == "__main__":
    unittest.main()