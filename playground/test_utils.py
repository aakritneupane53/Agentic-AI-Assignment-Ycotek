import unittest

from utils import calculate_average, get_user_name


class TestCalculateAverage(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(calculate_average([1, 2, 3]), 2)

    def test_empty_list_no_zero_division(self):
        self.assertEqual(calculate_average([]), 0)

    def test_none_input(self):
        self.assertEqual(calculate_average(None), 0)

    def test_empty_tuple(self):
        self.assertEqual(calculate_average(()), 0)


class TestGetUserName(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(get_user_name({"name": "alice"}), "ALICE")

    def test_none_user(self):
        self.assertEqual(get_user_name(None), "")

    def test_empty_user(self):
        self.assertEqual(get_user_name({}), "")

    def test_missing_name(self):
        self.assertEqual(get_user_name({"age": 3}), "")

    def test_name_none_no_type_error(self):
        self.assertEqual(get_user_name({"name": None}), "")

    def test_name_non_string(self):
        self.assertEqual(get_user_name({"name": 123}), "")


if __name__ == "__main__":
    unittest.main()
