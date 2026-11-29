import unittest

from pack_result import add_numbers, multiply_numbers, greet, is_number_bigger_than_10


class TestPackResult(unittest.TestCase):
    def test_number_result(self):
        self.assertEqual(add_numbers(2, 3), {'result': 5, 'status': 'success'})
        self.assertEqual(multiply_numbers(4, 6), {'result': 24, 'status': 'success'})

    def test_string_result(self):
        self.assertEqual(greet('Оля'), {'result': 'Привіт, Оля!', 'status': 'success'})

    def test_bool_result(self):
        self.assertEqual(is_number_bigger_than_10(5), {'result': False, 'status': 'success'})
        self.assertEqual(is_number_bigger_than_10(50), {'result': True, 'status': 'success'})


if __name__ == '__main__':
    unittest.main()