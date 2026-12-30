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

    def interpret_program(self, program):
        lexer = Lexer(program)
        parser = Parser(lexer.tokenize())
        interpreter = Interpreter()
        interpreter.interpret(parser.parse())
        return interpreter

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

    def test_number_variable_definition(self):
        TEST_PROGRAM = 'Number x = 12 * 2 - 1;'
        EXPECTED_RESULT = 23
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("x"))

    def test_number_variable_assignment(self):
        TEST_PROGRAM = 'Number x = 12 * 2 - 1;\n' \
                       'Number y = -3;\n' \
                       'x = x + y * 2;'
        EXPECTED_RESULT = 17
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("x"))

    def test_string_variable_definition(self):
        TEST_PROGRAM = 'String text = "Test message here.";'
        EXPECTED_RESULT = "Test message here."
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("text"))

    def test_string_variable_definition(self):
        TEST_PROGRAM = 'String text = "Test message here.";\n' \
                       'text = "Hello world";'
        EXPECTED_RESULT = "Hello world"
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("text"))
