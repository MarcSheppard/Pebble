from pebble.tokens import *
from pebble.pebble_error import *
import re

SYMBOL_REGEX = "[!=<>]"
INVALID_CHARACTER_REGEX = "[@]"


class Lexer:
    def __init__(self, source):
        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1
        self.current_character = None
        if source != "":
            self.current_character = self.source[0]

    def tokenize(self):
        tokens = []
        while self.position < len(self.source):
            if self.current_character.isalpha() or self.current_character == "_":
                tokens.append(self.get_identifier())
            elif self.current_character.isdigit() or self.current_character == "-":
                tokens.append(self.get_number_or_subtraction())
            elif self.current_character == "\"":
                tokens.append(self.get_string())
            elif self.current_character == "+":
                tokens.append(Token(TokenType.ADDITION, "", self.line, self.column))
                self.advance()
            elif self.current_character == "*":
                tokens.append(Token(TokenType.MULTIPLICATION, "", self.line, self.column))
                self.advance()
            elif self.current_character == "/":
                tokens.append(Token(TokenType.DIVISION, "", self.line, self.column))
                self.advance()
            elif re.match(SYMBOL_REGEX, self.current_character):
                tokens.append(self.get_symbol_expression())
            elif self.current_character == "(":
                tokens.append(Token(TokenType.LEFT_BRACKET, "", self.line, self.column))
                self.advance()
            elif self.current_character == ")":
                tokens.append(Token(TokenType.RIGHT_BRACKET, "", self.line, self.column))
                self.advance()
            elif self.current_character == ";":
                tokens.append(Token(TokenType.END_OF_LINE, "", self.line, self.column))
                self.advance()
            elif self.current_character == "#":
                self.skip_comment()
            elif re.match(INVALID_CHARACTER_REGEX, self.current_character):
                raise PebbleLexerError(f"Invalid character {self.current_character} at line {self.line}, column {self.column}")
            else:
                self.advance()
        tokens.append(Token(TokenType.EOF, "", self.line, self.column))
        return tokens

    def advance(self):
        self.position += 1
        self.column += 1
        if self.position < len(self.source):
            self.current_character = self.source[self.position]
            if self.current_character == "\n":
                self.line += 1
                self.column = 0
        else:
            self.current_character = None

    def get_identifier(self):
        line = self.line
        column = self.column
        name = ""
        while re.match("[A-Za-z0-9_]", self.current_character):
            name += self.current_character
            self.advance()
            if not self.current_character:
                break
        name = name.lower()

        # check for keywords
        if name == "print":
            return Token(TokenType.PRINT, "", line, column)
        elif name == "number":
            return Token(TokenType.TYPE_NUMBER, "", line, column)
        elif name == "string":
            return Token(TokenType.TYPE_STRING, "", line, column)
        elif name == "boolean":
            return Token(TokenType.TYPE_BOOLEAN, "", line, column)
        elif name == "true" or name == "false":
            return Token(TokenType.BOOLEAN, name, line, column)
        elif name == "and":
            return Token(TokenType.AND, "", line, column)
        elif name == "or":
            return Token(TokenType.OR, "", line, column)
        elif name == "xor":
            return Token(TokenType.XOR, "", line, column)
        elif name == "not":
            return Token(TokenType.NOT, "", line, column)
        else:
            return Token(TokenType.IDENTIFIER, name, line, column)

    def get_number(self):
        line = self.line
        column = self.column
        value = ""
        while re.match("[0-9.]", self.current_character):
            value += self.current_character
            self.advance()
            if not self.current_character:
                break
        if re.fullmatch("[0-9]+(\.[0-9]+)?", value) is None:
            raise PebbleLexerError(f"Invalid number {value} at line {line}, column {column}")
        return Token(TokenType.NUMBER, value, line, column)

    def get_string(self):
        line = self.line
        column = self.column
        self.advance()
        value = ""
        while self.current_character != "\"":
            value += self.current_character
            self.advance()
            if not self.current_character:
                break
        self.advance()
        return Token(TokenType.STRING, value, line, column)

    def get_symbol_expression(self):
        line = self.line
        column = self.column
        value = ""
        while re.match(SYMBOL_REGEX, self.current_character):
            value += self.current_character
            self.advance()
            if not self.current_character:
                break
        if value == "=":
            return Token(TokenType.SET_EQUAL, "", line, column)
        elif value == "==":
            return Token(TokenType.EQUAL, "", line, column)
        elif value == "!=":
            return Token(TokenType.NOT_EQUAL, "", line, column)
        elif value == "<":
            return Token(TokenType.SMALLER_THAN, "", line, column)
        elif value == "<=":
            return Token(TokenType.SMALLER_THAN_OR_EQUAL, "", line, column)
        elif value == ">":
            return Token(TokenType.GREATER_THAN, "", line, column)
        elif value == ">=":
            return Token(TokenType.GREATER_THAN_OR_EQUAL, "", line, column)
        else:
            raise PebbleLexerError(f"Unrecognised symbol {value} at line {line}, column {column}")

    def skip_comment(self):
        # keep skipping until an end of line character is detected
        while self.current_character != ";":
            self.advance()
        self.advance()

    def get_number_or_subtraction(self):
        line = self.line
        column = self.column
        if self.current_character.isdigit():    # if the sequence starts with a digit it's a number
            return self.get_number()
        self.advance()
        if self.current_character.isdigit():    # if it's a - followed by a digit it's a negative number
            token = self.get_number()
            token.value = "-" + token.value
            token.line = line
            token.column = column
            return token
        else:                                   # otherwise it's a subtraction
            token = Token(TokenType.SUBTRACTION, "", line, column)
            return token