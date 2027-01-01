import unittest
from pebble.interpreter import Interpreter
from pebble.parser import Parser
from pebble.lexer import Lexer
from pebble.semantic_analyser import SemanticAnalyser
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
        program = parser.parse()
        semantic_analyser = SemanticAnalyser()
        semantic_analyser.analyse(program)
        interpreter = Interpreter()
        interpreter.interpret(program)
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

    def test_equal_expression(self):
        TEST_EXPRESSION = '10 == 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_equal_expressionB(self):
        TEST_EXPRESSION = '10 == 10'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_not_equal_expression(self):
        TEST_EXPRESSION = '10 != 2'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_not_equal_expressionB(self):
        TEST_EXPRESSION = '2 != 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_smaller_than_expression(self):
        TEST_EXPRESSION = '0 < 2'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_smaller_than_expressionB(self):
        TEST_EXPRESSION = '2 < 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_smaller_than_expressionC(self):
        TEST_EXPRESSION = '3 < 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_smaller_than_or_equal_expression(self):
        TEST_EXPRESSION = '1 <= 2'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_smaller_than_or_equal_expressionB(self):
        TEST_EXPRESSION = '2 <= 2'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_smaller_than_or_equal_expressionC(self):
        TEST_EXPRESSION = '4 <= 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_bigger_than_expression(self):
        TEST_EXPRESSION = '0 > 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_bigger_than_expressionB(self):
        TEST_EXPRESSION = '2 > 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_bigger_than_expressionC(self):
        TEST_EXPRESSION = '3 > 2'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_bigger_than_or_equal_expression(self):
        TEST_EXPRESSION = '1 >= 2'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_bigger_than_or_equal_expressionB(self):
        TEST_EXPRESSION = '2 >= 2'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_bigger_than_or_equal_expressionC(self):
        TEST_EXPRESSION = '4 >= 2'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_and_expression(self):
        TEST_EXPRESSION = 'false and false'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_and_expressionB(self):
        TEST_EXPRESSION = 'true and false'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_and_expressionC(self):
        TEST_EXPRESSION = 'false and true'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_and_expressionD(self):
        TEST_EXPRESSION = 'true and true'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_or_expression(self):
        TEST_EXPRESSION = 'false or false'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_or_expressionB(self):
        TEST_EXPRESSION = 'true or false'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_or_expressionC(self):
        TEST_EXPRESSION = 'false or true'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_or_expressionD(self):
        TEST_EXPRESSION = 'true or true'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_xor_expression(self):
        TEST_EXPRESSION = 'false xor false'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_xor_expressionB(self):
        TEST_EXPRESSION = 'true xor false'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_xor_expressionC(self):
        TEST_EXPRESSION = 'false xor true'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_xor_expressionD(self):
        TEST_EXPRESSION = 'true xor true'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_not_expression(self):
        TEST_EXPRESSION = 'not false'
        EXPECTED_RESULT = True
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_not_expressionB(self):
        TEST_EXPRESSION = 'not true'
        EXPECTED_RESULT = False
        result = self.interpret_expression(TEST_EXPRESSION)
        self.assertEqual(EXPECTED_RESULT, result)

    def test_complex_expression(self):
        TEST_EXPRESSION = '(13 + 1) * 2 / 1.5 < 27 - 1 / 0.5 and not(5 * 3 + 1 == (4 - 1 / 2) * 2.53) or (true xor true)'
        EXPECTED_RESULT = True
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

    def test_string_variable_assignment(self):
        TEST_PROGRAM = 'String text = "Test message here.";\n' \
                       'text = "Hello world";'
        EXPECTED_RESULT = "Hello world"
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("text"))

    def test_boolean_variable_definition(self):
        TEST_PROGRAM = 'Boolean x = false;'
        EXPECTED_RESULT = False
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("x"))

    def test_boolean_variable_assignment(self):
        TEST_PROGRAM = 'Boolean x = false;\n' \
                       'x = true;'
        EXPECTED_RESULT = True
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("x"))

    def test_negate_operator(self):
        TEST_PROGRAM = 'Number x = 7.5;\n' \
                       'x = -x;\n'
        EXPECTED_RESULT = -7.5
        interpreter = self.interpret_program(TEST_PROGRAM)
        self.assertEqual(EXPECTED_RESULT, interpreter.environment.get_variable("x"))