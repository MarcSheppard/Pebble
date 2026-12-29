import unittest
from pebble.lexer import Lexer
from pebble.tokens import *
from pebble.pebble_error import PebbleLexerError


class TestPebbleLexer(unittest.TestCase):
    def test_tokenise_valid_program(self):
        TEST_PROGRAM = 'String message = "Hello world";\nprint(message);'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_STRING, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "message", 1, 8),
                           Token(TokenType.SET_EQUAL, "", 1, 16),
                           Token(TokenType.STRING, "Hello world", 1, 18),
                           Token(TokenType.END_OF_LINE, "", 1, 31),
                           Token(TokenType.PRINT, "", 2, 1),
                           Token(TokenType.LEFT_BRACKET, "", 2, 6),
                           Token(TokenType.IDENTIFIER, "message", 2, 7),
                           Token(TokenType.RIGHT_BRACKET, "", 2, 14),
                           Token(TokenType.END_OF_LINE, "", 2, 15),
                           Token(TokenType.EOF, "", 2, 16)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_number(self):
        TEST_PROGRAM = 'Number x = 12.5;'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_NUMBER, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "x", 1, 8),
                           Token(TokenType.SET_EQUAL, "", 1, 10),
                           Token(TokenType.NUMBER, "12.5", 1, 12),
                           Token(TokenType.END_OF_LINE, "", 1, 16),
                           Token(TokenType.EOF, "", 1, 17)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_negative_number(self):
        TEST_PROGRAM = 'Number x = -3.32;'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_NUMBER, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "x", 1, 8),
                           Token(TokenType.SET_EQUAL, "", 1, 10),
                           Token(TokenType.NUMBER, "-3.32", 1, 12),
                           Token(TokenType.END_OF_LINE, "", 1, 17),
                           Token(TokenType.EOF, "", 1, 18)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_negative_numberB(self):
        TEST_PROGRAM = 'Number x = -92;'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_NUMBER, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "x", 1, 8),
                           Token(TokenType.SET_EQUAL, "", 1, 10),
                           Token(TokenType.NUMBER, "-92", 1, 12),
                           Token(TokenType.END_OF_LINE, "", 1, 15),
                           Token(TokenType.EOF, "", 1, 16)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_boolean(self):
        TEST_PROGRAM = 'Boolean x = false;'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_BOOLEAN, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "x", 1, 9),
                           Token(TokenType.SET_EQUAL, "", 1, 11),
                           Token(TokenType.BOOLEAN, "false", 1, 13),
                           Token(TokenType.END_OF_LINE, "", 1, 18),
                           Token(TokenType.EOF, "", 1, 19)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_booleanB(self):
        TEST_PROGRAM = 'Boolean x = true;'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_BOOLEAN, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "x", 1, 9),
                           Token(TokenType.SET_EQUAL, "", 1, 11),
                           Token(TokenType.BOOLEAN, "true", 1, 13),
                           Token(TokenType.END_OF_LINE, "", 1, 17),
                           Token(TokenType.EOF, "", 1, 18)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_equation(self):
        TEST_PROGRAM = 'Number z = x + y - 2 * 4 / y;'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_NUMBER, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "z", 1, 8),
                           Token(TokenType.SET_EQUAL, "", 1, 10),
                           Token(TokenType.IDENTIFIER, "x", 1, 12),
                           Token(TokenType.ADDITION, "", 1, 14),
                           Token(TokenType.IDENTIFIER, "y", 1, 16),
                           Token(TokenType.SUBTRACTION, "", 1, 18),
                           Token(TokenType.NUMBER, "2", 1, 20),
                           Token(TokenType.MULTIPLICATION, "", 1, 22),
                           Token(TokenType.NUMBER, "4", 1, 24),
                           Token(TokenType.DIVISION, "", 1, 26),
                           Token(TokenType.IDENTIFIER, "y", 1, 28),
                           Token(TokenType.END_OF_LINE, "", 1, 29),
                           Token(TokenType.EOF, "", 1, 30)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_equivalence(self):
        TEST_PROGRAM = 'x == y'
        EXPECTED_TOKENS = [Token(TokenType.IDENTIFIER, "x", 1, 1),
                           Token(TokenType.EQUAL, "", 1, 3),
                           Token(TokenType.IDENTIFIER, "y", 1, 6),
                           Token(TokenType.EOF, "", 1, 7)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_inequivalence(self):
        TEST_PROGRAM = 'x != y'
        EXPECTED_TOKENS = [Token(TokenType.IDENTIFIER, "x", 1, 1),
                           Token(TokenType.NOT_EQUAL, "", 1, 3),
                           Token(TokenType.IDENTIFIER, "y", 1, 6),
                           Token(TokenType.EOF, "", 1, 7)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_comparisons(self):
        TEST_PROGRAM = '< <= > >='
        EXPECTED_TOKENS = [Token(TokenType.SMALLER_THAN, "", 1, 1),
                           Token(TokenType.SMALLER_THAN_OR_EQUAL, "", 1, 3),
                           Token(TokenType.GREATER_THAN, "", 1, 6),
                           Token(TokenType.GREATER_THAN_OR_EQUAL, "", 1, 8),
                           Token(TokenType.EOF, "", 1, 10)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_boolean_operators(self):
        TEST_PROGRAM = 'true and true or false xor 2 > -2.21;'
        EXPECTED_TOKENS = [Token(TokenType.BOOLEAN, "true", 1, 1),
                           Token(TokenType.AND, "", 1, 6),
                           Token(TokenType.BOOLEAN, "true", 1, 10),
                           Token(TokenType.OR, "", 1, 15),
                           Token(TokenType.BOOLEAN, "false", 1, 18),
                           Token(TokenType.XOR, "", 1, 24),
                           Token(TokenType.NUMBER, "2", 1, 28),
                           Token(TokenType.GREATER_THAN, "", 1, 30),
                           Token(TokenType.NUMBER, "-2.21", 1, 32),
                           Token(TokenType.END_OF_LINE, "", 1, 37),
                           Token(TokenType.EOF, "", 1, 38)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_not(self):
        TEST_PROGRAM = 'not x == 0;'
        EXPECTED_TOKENS = [Token(TokenType.NOT, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "x", 1, 5),
                           Token(TokenType.EQUAL, "", 1, 7),
                           Token(TokenType.NUMBER, "0", 1, 10),
                           Token(TokenType.END_OF_LINE, "", 1, 11),
                           Token(TokenType.EOF, "", 1, 12)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_valid_negation(self):
        TEST_PROGRAM = 'y = -x;'
        EXPECTED_TOKENS = [Token(TokenType.IDENTIFIER, "y", 1, 1),
                           Token(TokenType.SET_EQUAL, "", 1, 3),
                           Token(TokenType.SUBTRACTION, "", 1, 5),
                           Token(TokenType.IDENTIFIER, "x", 1, 6),
                           Token(TokenType.END_OF_LINE, "", 1, 7),
                           Token(TokenType.EOF, "", 1, 8)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_tokenise_invalid_number(self):
        TEST_PROGRAM = 'Number broken_num = 123.45.6;'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_tokenise_invalid_numberB(self):
        TEST_PROGRAM = 'Number broken_num = 291.22.;'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_tokenise_invalid_numberC(self):
        TEST_PROGRAM = 'Number broken_num = 482.;'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_tokenise_invalid_character(self):
        TEST_PROGRAM = 'Number broken_num = 482@;'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_tokenise_invalid_comparison(self):
        TEST_PROGRAM = 'x !=! y'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_tokenise_invalid_comparisonB(self):
        TEST_PROGRAM = 'x <<= y'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_tokenise_invalid_comparisonC(self):
        TEST_PROGRAM = 'x === y'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_tokenise_invalid_comparisonD(self):
        TEST_PROGRAM = 'x >> y'
        lexer = Lexer(TEST_PROGRAM)
        with self.assertRaises(PebbleLexerError):
            lexer.tokenize()

    def test_skip_comment(self):
        TEST_PROGRAM = '# Don\'t read this;\nString name = "Michele";'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_STRING, "", 2, 1),
                           Token(TokenType.IDENTIFIER, "name", 2, 8),
                           Token(TokenType.SET_EQUAL, "", 2, 13),
                           Token(TokenType.STRING, "Michele", 2, 15),
                           Token(TokenType.END_OF_LINE, "", 2, 24),
                           Token(TokenType.EOF, "", 2, 25)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_skip_commentB(self):
        TEST_PROGRAM = '# Don\'t read this\nString name = "Michele";'
        EXPECTED_TOKENS = [Token(TokenType.EOF, "", 2, 25)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)

    def test_skip_commentC(self):
        TEST_PROGRAM = 'String name = "Michele";\n# Don\'t read this;'
        EXPECTED_TOKENS = [Token(TokenType.TYPE_STRING, "", 1, 1),
                           Token(TokenType.IDENTIFIER, "name", 1, 8),
                           Token(TokenType.SET_EQUAL, "", 1, 13),
                           Token(TokenType.STRING, "Michele", 1, 15),
                           Token(TokenType.END_OF_LINE, "", 1, 24),
                           Token(TokenType.EOF, "", 2, 19)]
        lexer = Lexer(TEST_PROGRAM)
        tokens = lexer.tokenize()
        self.assertEqual(EXPECTED_TOKENS, tokens)
