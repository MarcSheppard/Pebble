import unittest
from pebble.interpreter import *
from pebble.parser import Parser
from pebble.lexer import Lexer
from pebble.pebble_error import PebbleRuntimeError


class TestPebbleInterpreter(unittest.TestCase):
    def interpret_expression(self, expression):
        lexer = Lexer(expression)
        parser = Parser(lexer.tokenize())
        interpreter = Interpreter()
        return interpreter.evaluate(parser.parse_logical_expression())

    def test_addition_expression(self):
        TEST_EXPRESSION = '12 + 8 + 1.1'
        EXPECTED_RESULT = 21.1
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_subtraction_expression(self):
        TEST_EXPRESSION = '32 - 5'
        EXPECTED_RESULT = 27
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_multiplication_expression(self):
        TEST_EXPRESSION = '5 * 3.5'
        EXPECTED_RESULT = 17.5
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_division_expression(self):
        TEST_EXPRESSION = '10 / 2'
        EXPECTED_RESULT = 5
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_numerical_expression(self):
        TEST_EXPRESSION = '6 * (3 + 2) / 2 - 1'
        EXPECTED_RESULT = 14
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)