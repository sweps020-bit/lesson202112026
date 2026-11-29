import unittest

from add_prefix import get_message, get_error, get_warning


class TestAddPrefix(unittest.TestCase):
    def test_info_prefix(self):
        self.assertEqual(get_message(), '[INFO] Application started')

    def test_prefix_with_arguments(self):
        self.assertEqual(get_error(404), '[ERROR] Something went wrong, code 404')
        self.assertEqual(get_warning('C'), '[WARNING] Disk C is almost full')

    def test_function_name_is_kept(self):
        self.assertEqual(get_message.__name__, 'get_message')


if __name__ == '__main__':
    unittest.main()