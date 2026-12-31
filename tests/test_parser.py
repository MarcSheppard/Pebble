import unittest

from pebble.lexer import Lexer
from pebble.parser import *


class TestParser(unittest.TestCase):
    def parse_logical_expression(self, source):
        tokens = Lexer(source).tokenize()
        parser = Parser(tokens)
        return parser.parse_logical_expression()

    def parse_expression(self, source):
        tokens = Lexer(source).tokenize()
        parser = Parser(tokens)
        return parser.parse_expression()

    def parse_statement(self, source):
        tokens = Lexer(source).tokenize()
        parser = Parser(tokens)
        return parser.parse_statement()

    def parse(self, source):
        tokens = Lexer(source).tokenize()
        parser = Parser(tokens)
        return parser.parse()

    def test_number_expression(self):
        result = self.parse_expression("42")

        expected = NumberExpression(42.0)

        self.assertEqual(expected, result)

    def test_string_expression(self):
        result = self.parse_expression('"Hello world"')

        expected = StringExpression("Hello world")

        self.assertEqual(expected, result)

    def test_addition(self):
        result = self.parse_expression("2 + 3")

        expected = BinaryExpression(
            NumberExpression(2.0),
            NumberExpression(3.0),
            OperatorType.ADDITION,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_multiplication(self):
        result = self.parse_expression("1.3 * 2")

        expected = BinaryExpression(
            NumberExpression(1.3),
            NumberExpression(2),
            OperatorType.MULTIPLICATION,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_division(self):
        result = self.parse_expression("3.1 / 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.DIVISION,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_factor(self):
        result = self.parse_expression("1.3 * 2 / 3")

        expected = BinaryExpression(
            BinaryExpression(
                NumberExpression(1.3),
                NumberExpression(2),
                OperatorType.MULTIPLICATION,
                1,
                1
            ),
            NumberExpression(3),
            OperatorType.DIVISION,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_factorB(self):
        result = self.parse_expression("1.3 / 2 * 3")

        expected = BinaryExpression(
            BinaryExpression(
                NumberExpression(1.3),
                NumberExpression(2),
                OperatorType.DIVISION,
                1,
                1
            ),
            NumberExpression(3),
            OperatorType.MULTIPLICATION,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_subtraction(self):
        result = self.parse_expression("3.1 - 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.SUBTRACTION,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_greater_than(self):
        result = self.parse_expression("3.1 > 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.BIGGER_THAN,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_greater_than_or_equal(self):
        result = self.parse_expression("3.1 >= 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.BIGGER_THAN_OR_EQUAL,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_smaller_than(self):
        result = self.parse_expression("3.1 < 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.SMALLER_THAN,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_smaller_than_or_equal(self):
        result = self.parse_expression("3.1 <= 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.SMALLER_THAN_OR_EQUAL,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_equal(self):
        result = self.parse_expression("3.1 == 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.EQUAL,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_not_equal(self):
        result = self.parse_expression("3.1 != 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.NOT_EQUAL,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_complex_expression(self):
        result = self.parse_expression("3 * 2 + 1 / 3 - 2.2 < 1 + 0.01")

        expected = BinaryExpression(
            BinaryExpression(
                BinaryExpression(
                    BinaryExpression(
                        NumberExpression(3),
                        NumberExpression(2),
                        OperatorType.MULTIPLICATION,
                        1,
                        1
                    ),
                    BinaryExpression(
                        NumberExpression(1),
                        NumberExpression(3),
                        OperatorType.DIVISION,
                        1,
                        9
                    ),
                    OperatorType.ADDITION,
                    1,
                    1
                ),
                NumberExpression(2.2),
                OperatorType.SUBTRACTION,
                1,
                1
            ),
            BinaryExpression(
                NumberExpression(1),
                NumberExpression(0.01),
                OperatorType.ADDITION,
                1,
                23
            ),
            OperatorType.SMALLER_THAN,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_redundant_brackets(self):
        result = self.parse_expression("((3.1)) != 2.2")

        expected = BinaryExpression(
            NumberExpression(3.1),
            NumberExpression(2.2),
            OperatorType.NOT_EQUAL,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_brackets(self):
        result = self.parse_expression("(3 + 2) * 2")

        expected = BinaryExpression(
            BinaryExpression(
                NumberExpression(3),
                NumberExpression(2),
                OperatorType.ADDITION,
                1,
                2
            ),
            NumberExpression(2),
            OperatorType.MULTIPLICATION,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_logical_comparison_and(self):
        result = self.parse_logical_expression("x > y and x < 0")

        expected = BinaryExpression(
            BinaryExpression(
                VariableExpression("x"),
                VariableExpression("y"),
                OperatorType.BIGGER_THAN,
                1,
                1
            ),
            BinaryExpression(
                VariableExpression("x"),
                NumberExpression(0.0),
                OperatorType.SMALLER_THAN,
                1,
                11
            ),
            OperatorType.AND_COMPARISON,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_logical_comparison_or(self):
        result = self.parse_logical_expression("x > y or x < 0")

        expected = BinaryExpression(
            BinaryExpression(
                VariableExpression("x"),
                VariableExpression("y"),
                OperatorType.BIGGER_THAN,
                1,
                1
            ),
            BinaryExpression(
                VariableExpression("x"),
                NumberExpression(0.0),
                OperatorType.SMALLER_THAN,
                1,
                10
            ),
            OperatorType.OR_COMPARISON,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_logical_comparison_xor(self):
        result = self.parse_logical_expression("x > y xor x < 0")

        expected = BinaryExpression(
            BinaryExpression(
                VariableExpression("x"),
                VariableExpression("y"),
                OperatorType.BIGGER_THAN,
                1,
                1
            ),
            BinaryExpression(
                VariableExpression("x"),
                NumberExpression(0.0),
                OperatorType.SMALLER_THAN,
                1,
                11
            ),
            OperatorType.XOR_COMPARISON,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_logical_comparison_brackets(self):
        result = self.parse_logical_expression("(x or y) and (x or z)")

        expected = BinaryExpression(
            BinaryExpression(
                VariableExpression("x"),
                VariableExpression("y"),
                OperatorType.OR_COMPARISON,
                1,
                2
            ),
            BinaryExpression(
                VariableExpression("x"),
                VariableExpression("z"),
                OperatorType.OR_COMPARISON,
                1,
                15
            ),
            OperatorType.AND_COMPARISON,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_variable_definition_statement_bool(self):
        result = self.parse_statement("Boolean test = false;")
        expected = VariableDefinitionStatement(
            VariableType.BOOLEAN,
            "test",
            BooleanExpression(False),
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_variable_definition_statement_boolB(self):
        result = self.parse_statement("Boolean test = true;")
        expected = VariableDefinitionStatement(
            VariableType.BOOLEAN,
            "test",
            BooleanExpression(True),
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_variable_definition_statement_number(self):
        result = self.parse_statement("Number num = 12.3;")
        expected = VariableDefinitionStatement(
            VariableType.NUMBER,
            "num",
            NumberExpression(12.3),
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_variable_definition_statement_string(self):
        result = self.parse_statement('String message = "Hello";')
        expected = VariableDefinitionStatement(
            VariableType.STRING,
            "message",
            StringExpression("Hello"),
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_variable_assignment_statement_boolean(self):
        result = self.parse_statement("test = true;")
        expected = AssignmentStatement(
            "test",
            BooleanExpression(True),
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_variable_assignment_statement_number(self):
        result = self.parse_statement("test = 23.0;")
        expected = AssignmentStatement(
            "test",
            NumberExpression(23.0),
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_variable_assignment_statement_string(self):
        result = self.parse_statement('test = "Another";')
        expected = AssignmentStatement(
            "test",
            StringExpression("Another"),
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_print_statement(self):
        result = self.parse('print("Hello world");')
        expected = Program(
            [
                PrintStatement(
                    StringExpression("Hello world"),
                    1,
                    1
                )
            ]
        )
        self.assertEqual(expected, result)

    def test_not_operation(self):
        result = self.parse_logical_expression('x and not y;')
        expected = BinaryExpression(
            VariableExpression("x"),
            UnaryExpression(
                VariableExpression("y"),
                OperatorType.NOT,
                1,
                7
            ),
            OperatorType.AND_COMPARISON,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_not_operationB(self):
        result = self.parse_logical_expression('not (x > y);')
        expected = UnaryExpression(
            BinaryExpression(
                VariableExpression("x"),
                VariableExpression("y"),
                OperatorType.BIGGER_THAN,
                1,
                6
            ),
            OperatorType.NOT,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_negation_operation(self):
        result = self.parse_logical_expression('x <= -y;')
        expected = BinaryExpression(
            VariableExpression("x"),
            UnaryExpression(
                VariableExpression("y"),
                OperatorType.NEGATE,
                1,
                6
            ),
            OperatorType.SMALLER_THAN_OR_EQUAL,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_negation_operationB(self):
        result = self.parse_logical_expression('-(x * 10);')
        expected = UnaryExpression(
            BinaryExpression(
                VariableExpression("x"),
                NumberExpression(10),
                OperatorType.MULTIPLICATION,
                1,
                3
            ),
            OperatorType.NEGATE,
            1,
            1
        )

        self.assertEqual(expected, result)

    def test_print_statementB(self):
        result = self.parse('print(-563.21);')
        expected = Program(
            [
                PrintStatement(
                    NumberExpression(-563.21),
                    1,
                    1
                )
            ]
        )
        self.assertEqual(expected, result)

    def test_print_statementB(self):
        result = self.parse('print(x + y);')
        expected = Program(
            [
                PrintStatement(
                    BinaryExpression(
                        VariableExpression("x"),
                        VariableExpression("y"),
                        OperatorType.ADDITION,
                        1,
                        7
                    ),
                    1,
                    1
                )
            ]
        )
        self.assertEqual(expected, result)

    def test_full_parse(self):
        result = self.parse("Number x = 12.3;\n"
                            "Number y = -3;\n"
                            "x = x + y;")
        expected = Program(
            [
                VariableDefinitionStatement(
                    VariableType.NUMBER,
                    "x",
                    NumberExpression(12.3),
                    1,
                    1
                ),
                VariableDefinitionStatement(
                    VariableType.NUMBER,
                    "y",
                    NumberExpression(-3),
                    2,
                    1
                ),
                AssignmentStatement(
                    "x",
                    BinaryExpression(
                        VariableExpression("x"),
                        VariableExpression("y"),
                        OperatorType.ADDITION,
                        3,
                        5
                    ),
                    3,
                    1
                )
            ]
        )
        self.assertEqual(expected, result)

    def test_full_parseB(self):
        result = self.parse("Number x = 12.3;\n"
                            "Number y = -3;\n"
                            "Boolean result = x >= y;\n"
                            "print(result);")
        expected = Program(
            [
                VariableDefinitionStatement(
                    VariableType.NUMBER,
                    "x",
                    NumberExpression(12.3),
                    1,
                    1
                ),
                VariableDefinitionStatement(
                    VariableType.NUMBER,
                    "y",
                    NumberExpression(-3),
                    2,
                    1
                ),
                VariableDefinitionStatement(
                    VariableType.BOOLEAN,
                    "result",
                    BinaryExpression(
                        VariableExpression("x"),
                        VariableExpression("y"),
                        OperatorType.BIGGER_THAN_OR_EQUAL,
                        3,
                        18
                    ),
                    3,
                    1
                ),
                PrintStatement(
                    VariableExpression("result"),
                    4,
                    1
                )
            ]
        )
        self.assertEqual(expected, result)

    def test_unclosed_brackets(self):
        with self.assertRaises(PebbleSyntaxError):
            result = self.parse_expression("(23 + 2 * 2")

    def test_unclosed_bracketsB(self):
        with self.assertRaises(PebbleSyntaxError):
            result = self.parse_expression("(23 + 2 >= (2 * 9.5)")

    def test_unexpected_closed_bracketsB(self):
        with self.assertRaises(PebbleSyntaxError):
            result = self.parse("23 + 2) >= 2 * 9.5")

    def test_invalid_print_statement(self):
        with self.assertRaises(PebbleSyntaxError):
            result = self.parse('print "Hello world";')

    def test_invalid_print_statementB(self):
        with self.assertRaises(PebbleSyntaxError):
            result = self.parse('print("Hello world";')

    def test_invalid_print_statementC(self):
        with self.assertRaises(PebbleSyntaxError):
            result = self.parse('prnt("Hello world");')

    def test_invalid_program(self):
        with self.assertRaises(PebbleSyntaxError):
            result = self.parse('print("Hello world");'
                                'print(10 + 20 * 3);'
                                'number age = 30;'
                                'print(age;'
                                'age = age + 1;')