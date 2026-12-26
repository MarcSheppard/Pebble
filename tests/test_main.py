import unittest
from pebble.main import get_program_file


class TestPebble(unittest.TestCase):
    def test_read_valid_file(self):
        TEST_MESSAGE = 'String message = "Hello world";\nprint(message);'
        program = get_program_file("../examples/hello.peb")
        self.assertEqual(TEST_MESSAGE, program)

    def test_read_empty_file(self):
        program = get_program_file("../examples/empty.peb")
        self.assertEqual(None, program)

    def test_read_missing_file(self):
        program = get_program_file("../examples/doesnotexist.peb")
        self.assertEqual(None, program)
