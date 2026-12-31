from pebble.tokens import *
from pebble.pebble_error import PebbleSyntaxError


class OperatorType(Enum):
    ADDITION = auto()
    SUBTRACTION = auto()
    MULTIPLICATION = auto()
    DIVISION = auto()
    NEGATE = auto()
    EQUAL = auto()
    NOT_EQUAL = auto()
    BIGGER_THAN = auto()
    BIGGER_THAN_OR_EQUAL = auto()
    SMALLER_THAN = auto()
    SMALLER_THAN_OR_EQUAL = auto()
    NOT = auto()
    OR_COMPARISON = auto()
    AND_COMPARISON = auto()
    XOR_COMPARISON = auto()


class VariableType(Enum):
    BOOLEAN = auto()
    NUMBER = auto()
    STRING = auto()


TYPE_MAPPING = {
    TokenType.TYPE_BOOLEAN: VariableType.BOOLEAN,
    TokenType.TYPE_NUMBER: VariableType.NUMBER,
    TokenType.TYPE_STRING: VariableType.STRING
}


class ASTNode:
    pass


class Expression(ASTNode):
    pass


class Statement(ASTNode):
    pass


@dataclass
class NumberExpression(Expression):
    number: float


@dataclass
class StringExpression(Expression):
    string: str


@dataclass
class BooleanExpression(Expression):
    boolean: bool


@dataclass
class VariableExpression(Expression):
    name: str


@dataclass
class UnaryExpression(Expression):
    expression: ASTNode
    operator: OperatorType
    line: int
    column: int


@dataclass
class BinaryExpression(Expression):
    left_expression: ASTNode
    right_expression: ASTNode
    operator: OperatorType
    line: int
    column: int


@dataclass
class VariableDefinitionStatement(Statement):
    type: VariableType
    name: str
    expression: Expression
    line: int
    column: int


@dataclass
class AssignmentStatement(Statement):
    name: str
    expression: Expression
    line: int
    column: int


@dataclass
class PrintStatement(Statement):
    expression: Expression
    line: int
    column: int


@dataclass
class Program(ASTNode):
    statements: list[Statement]


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.token_index = 0
        self.line = 1
        self.column = 1

    def get_current_token(self):
        return self.tokens[self.token_index]

    def advance(self):
        token = self.get_current_token()
        self.token_index += 1
        if self.token_index < len(self.tokens):
            new_token = self.tokens[self.token_index]
            self.line = new_token.line
            self.column = new_token.column
        return token

    def check(self, *expected_types):
        return self.get_current_token().type in expected_types

    def expect(self, *expected_types):
        token = self.get_current_token()
        if token.type not in expected_types:
            raise PebbleSyntaxError(
                f"Unexpected token {token.value} of type {token.type} at line {token.line}, column {token.column}. Expected token of type {expected_types}")
        return self.advance()

    def parse(self):
        program = self.parse_statements()
        self.expect(TokenType.EOF)
        return program

    def parse_primary(self):
        token = self.expect(TokenType.LEFT_BRACKET, TokenType.NUMBER, TokenType.STRING, TokenType.BOOLEAN,
                            TokenType.IDENTIFIER)
        if token.type == TokenType.LEFT_BRACKET:
            expression = self.parse_logical_expression()
            self.expect(TokenType.RIGHT_BRACKET)
            return expression
        elif token.type == TokenType.NUMBER:
            return NumberExpression(float(token.value))
        elif token.type == TokenType.BOOLEAN:
            return BooleanExpression(token.value == "true")
        elif token.type == TokenType.IDENTIFIER:
            return VariableExpression(token.value)
        else:
            return StringExpression(token.value)

    # parses operations on a single operand (e.g. NOT) then passes control to parse_primary()
    def parse_unary(self):
        line = self.line
        column = self.column
        if self.check(TokenType.LEFT_BRACKET, TokenType.NUMBER, TokenType.STRING, TokenType.BOOLEAN,
                      TokenType.IDENTIFIER):
            return self.parse_primary()

        token = self.expect(TokenType.NOT, TokenType.SUBTRACTION)
        if token.type == TokenType.NOT:
            expression = UnaryExpression(
                self.parse_unary(),
                OperatorType.NOT,
                line,
                column
            )
            return expression
        else:
            expression = UnaryExpression(
                self.parse_unary(),
                OperatorType.NEGATE,
                line,
                column
            )
            return expression

    # parses multiplication and division operations then passes control to parse_unary()
    def parse_factor(self):
        line = self.line
        column = self.column
        expression = self.parse_unary()  # get left and starting operand
        while self.check(TokenType.MULTIPLICATION, TokenType.DIVISION):
            operator_token = self.advance()
            right_operand = self.parse_unary()
            operator = OperatorType.MULTIPLICATION if operator_token.type == TokenType.MULTIPLICATION else OperatorType.DIVISION
            expression = BinaryExpression(expression, right_operand, operator, line, column)
        return expression

    # parses addition and subtraction operations then passes control to parse_factor()
    def parse_term(self):
        line = self.line
        column = self.column
        expression = self.parse_factor()  # get left and starting factor expression
        while self.check(TokenType.ADDITION, TokenType.SUBTRACTION):
            operator_token = self.advance()
            right_operand = self.parse_factor()
            operator = OperatorType.ADDITION if operator_token.type == TokenType.ADDITION else OperatorType.SUBTRACTION
            expression = BinaryExpression(expression, right_operand, operator, line, column)
        return expression

    # parses numerical comparisons then passes control to parse_term()
    def parse_expression(self):
        line = self.line
        column = self.column
        expression = self.parse_term()  # get left and starting term expression
        while self.check(TokenType.SMALLER_THAN, TokenType.SMALLER_THAN_OR_EQUAL, TokenType.GREATER_THAN,
                         TokenType.GREATER_THAN_OR_EQUAL, TokenType.EQUAL, TokenType.NOT_EQUAL):
            operator_token = self.advance()
            right_operand = self.parse_term()
            operator = None
            if operator_token.type == TokenType.SMALLER_THAN:
                operator = OperatorType.SMALLER_THAN
            elif operator_token.type == TokenType.SMALLER_THAN_OR_EQUAL:
                operator = OperatorType.SMALLER_THAN_OR_EQUAL
            elif operator_token.type == TokenType.GREATER_THAN:
                operator = OperatorType.BIGGER_THAN
            elif operator_token.type == TokenType.GREATER_THAN_OR_EQUAL:
                operator = OperatorType.BIGGER_THAN_OR_EQUAL
            elif operator_token.type == TokenType.EQUAL:
                operator = OperatorType.EQUAL
            else:
                operator = OperatorType.NOT_EQUAL
            expression = BinaryExpression(expression, right_operand, operator, line, column)
        return expression

    # parses logical comparisons then passes control to parse_expression()
    def parse_logical_expression(self):
        line = self.line
        column = self.column
        expression = self.parse_expression()  # get left and starting term expression
        while self.check(TokenType.AND, TokenType.OR, TokenType.XOR):
            operator_token = self.advance()
            right_operand = self.parse_expression()
            operator = None
            if operator_token.type == TokenType.AND:
                operator = OperatorType.AND_COMPARISON
            elif operator_token.type == TokenType.OR:
                operator = OperatorType.OR_COMPARISON
            else:
                operator = OperatorType.XOR_COMPARISON
            expression = BinaryExpression(expression, right_operand, operator, line, column)
        return expression

    # parses a program into a list of statements
    def parse_statements(self):
        program = Program([])
        while not self.check(TokenType.EOF):
            program.statements.append(self.parse_statement())
        return program

    # parses what kind of statement is being processed then passes control to parse_assignment() or parse_print()
    def parse_statement(self):
        statement = None
        if self.check(TokenType.TYPE_STRING, TokenType.TYPE_NUMBER, TokenType.TYPE_BOOLEAN, TokenType.IDENTIFIER):
            statement = self.parse_assignment()
        elif self.check(TokenType.PRINT):
            statement = self.parse_print()
        else:
            token = self.get_current_token()
            raise PebbleSyntaxError(f'Unrecognised token {token} at start of statement at line '
                                    f'{token.line}, column {token.column}')
        self.expect(TokenType.END_OF_LINE)
        return statement

    # parses an assignment statement and passes control to parse_logical_expression()
    def parse_assignment(self):
        line = self.line
        column = self.column
        variable_type = None
        if self.check(TokenType.TYPE_STRING, TokenType.TYPE_NUMBER, TokenType.TYPE_BOOLEAN):
            variable_type = self.advance()
        variable_token = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.SET_EQUAL)
        assignment_expression = self.parse_logical_expression()

        if variable_type is not None:
            declared_type = TYPE_MAPPING[variable_type.type]
            return VariableDefinitionStatement(declared_type, variable_token.value, assignment_expression, line, column)
        else:
            return AssignmentStatement(variable_token.value, assignment_expression, line, column)

    # parses a print statement and passes control to parse_logical_expression()
    def parse_print(self):
        line = self.line
        column = self.column
        self.expect(TokenType.PRINT)
        self.expect(TokenType.LEFT_BRACKET)
        expression = self.parse_logical_expression()
        self.expect(TokenType.RIGHT_BRACKET)
        return PrintStatement(expression, line, column)
