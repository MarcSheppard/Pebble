import unittest

from pebble.lexer import Lexer
from pebble.parser import Parser
from pebble.semantic_analyser import SemanticAnalyser
from pebble.pebble_error import PebbleSemanticError


class TestSemanticAnalyser(unittest.TestCase):
    def analyse(self, source):
        tokens = Lexer(source).tokenize()
        parser = Parser(tokens)
        program = parser.parse()
        semantic_analyser = SemanticAnalyser()
        semantic_analyser.analyse(program)

    def test_assigning_undeclared_variable(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 10;\n'
                         'y = 20;\n'
                         'print(x + y);')

    def test_assigning_undeclared_variableB(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = false;\n'
                         'y = true;\n'
                         'print(x or y);')

    def test_assigning_undeclared_variableC(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('x = "Hello!";\n'
                         'print(x);')

    def test_declared_variable_type_mismatch(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = "Hello";')

    def test_declared_variable_type_mismatchB(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = "Hello";')

    def test_declared_variable_type_mismatchC(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('String x = 10;')

    def test_declared_variable_type_mismatchD(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('String x = false;')

    def test_declared_variable_type_mismatch_complex(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 13 * (2.5 + 1) < 36 / 1.01;')

    def test_declared_variable_type_mismatch_complexB(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number y = 9;\n'
                         'Boolean x = 201 * 2 + 1 / -y;')

    def test_variable_reassignment_type_mismatch(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9;\n'
                         'x = false;')

    def test_variable_reassignment_type_mismatchB(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9;\n'
                         'x = "TEST";')

    def test_variable_reassignment_type_mismatchC(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = false;\n'
                         'x = 10;')

    def test_variable_reassignment_type_mismatchD(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('String x = "test string";\n'
                         'x = 12.49291;')

    def test_undeclared_variable_used_in_expression(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9;\n'
                         'Number z = x + y;')

    def test_undeclared_variable_used_in_expressionB(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 12 > 1;\n'
                         'Boolean z = x or y;')

    def test_undeclared_variable_used_in_expressionC(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('String x = "TEST MESSAGE.";\n'
                         'print(x == y);')

    def test_declared_variable_type_mismatch_smaller_than(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9 < 3;')

    def test_declared_variable_type_mismatch_smaller_than_or_equal(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9 <= 3;')

    def test_declared_variable_type_mismatch_bigger_than(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9 > 3;')

    def test_declared_variable_type_mismatch_bigger_than_or_equal(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9 >= 3;')

    def test_declared_variable_type_mismatch_equal(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9 == 3;')

    def test_declared_variable_type_mismatch_not_equal(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 9 != 3;')

    def test_declared_variable_type_mismatch_and(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = true and true;')

    def test_declared_variable_type_mismatch_or(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = false or true;')

    def test_declared_variable_type_mismatch_xor(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = false xor true;')

    def test_declared_variable_type_mismatch_not(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = not false;')

    def test_declared_variable_type_addition(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 3 + 5;')

    def test_declared_variable_type_subtraction(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 3 - 5;')

    def test_declared_variable_type_multiplication(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 3 * 5;')

    def test_declared_variable_type_division(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 3 / 5;')

    def test_declared_variable_type_negate(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 4;\n'
                         'Boolean y = -x;')

    def test_invalid_input_datatype_smaller_than(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 123 < "hello";')

    def test_valid_input_datatype_smaller_than(self):
        self.analyse('Boolean x = 123 < 482;')
        self.assertTrue(True)

    def test_invalid_input_datatype_smaller_than_or_equal(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 123 <= "hello";')

    def test_valid_input_datatype_smaller_than_or_equal(self):
        self.analyse('Boolean x = 123 <= 482;')
        self.assertTrue(True)

    def test_invalid_input_datatype_bigger_than(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 123 > "hello";')

    def test_valid_input_datatype_bigger_than(self):
        self.analyse('Boolean x = 123 > 482;')
        self.assertTrue(True)

    def test_invalid_input_datatype_bigger_than_or_equal(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = 123 >= "hello";')

    def test_valid_input_datatype_bigger_than_or_equal(self):
        self.analyse('Boolean x = 123 >= 482;')
        self.assertTrue(True)

    def test_valid_input_datatype_equal(self):
        self.analyse('Boolean x = 123 == "hello";')
        self.assertTrue(True)

    def test_valid_input_datatype_equalB(self):
        self.analyse('Boolean x = 123 == 482;')
        self.assertTrue(True)

    def test_valid_input_datatype_not_equal(self):
        self.analyse('Boolean x = 123 != "hello";')
        self.assertTrue(True)

    def test_valid_input_datatype_not_equal(self):
        self.analyse('Boolean x = 123 != 482;')
        self.assertTrue(True)

    def test_invalid_input_datatype_and(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = true and "hello";')

    def test_valid_input_datatype_and(self):
        self.analyse('Boolean x = true and true;')
        self.assertTrue(True)

    def test_invalid_input_datatype_or(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = true or "hello";')

    def test_valid_input_datatype_or(self):
        self.analyse('Boolean x = true or true;')
        self.assertTrue(True)

    def test_invalid_input_datatype_xor(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = true xor "hello";')

    def test_valid_input_datatype_xor(self):
        self.analyse('Boolean x = true xor true;')
        self.assertTrue(True)

    def test_invalid_input_datatype_not(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Boolean x = not "hello";')

    def test_valid_input_datatype_not(self):
        self.analyse('Boolean x = not true;')
        self.assertTrue(True)

    def test_invalid_input_datatype_addition(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 12 + "hello";')

    def test_valid_input_datatype_addition(self):
        self.analyse('Number x = 12 + 3;')
        self.assertTrue(True)

    def test_invalid_input_datatype_subtraction(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 12 - "hello";')

    def test_valid_input_datatype_addition(self):
        self.analyse('Number x = 12 - 3;')
        self.assertTrue(True)

    def test_invalid_input_datatype_multiplication(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 12 * "hello";')

    def test_valid_input_datatype_multiplication(self):
        self.analyse('Number x = 12 * 3;')
        self.assertTrue(True)

    def test_invalid_input_datatype_division(self):
        with self.assertRaises(PebbleSemanticError):
            self.analyse('Number x = 12 / "hello";')

    def test_valid_input_datatype_division(self):
        self.analyse('Number x = 12 / 3;')
        self.assertTrue(True)
