from pebble.environment import *
from pebble.parser import *
from pebble.pebble_error import PebbleRuntimeError


class Interpreter:
    def __init__(self):
        self.environment = Environment()

    # runs the given program
    def interpret(self, program):
        for statement in program.statements:
            self.execute(statement)

    # evaluates an expression and returns it's value
    def evaluate(self, expression):
        if isinstance(expression, BinaryExpression):
            return self.evaluate_binary(expression)
        elif isinstance(expression, UnaryExpression):
            return self.evaluate_unary(expression)
        elif isinstance(expression, NumberExpression):
            return expression.number
        elif isinstance(expression, BooleanExpression):
            return expression.boolean
        elif isinstance(expression, StringExpression):
            return expression.string
        elif isinstance(expression, VariableExpression):
            return self.environment.get_variable(expression.name)
        else:
            raise PebbleRuntimeError(f'Unrecognised expression of type {type(expression)} encountered.')

    # executes the given statement
    def execute(self, statement):
        if isinstance(statement, VariableDefinitionStatement):
            value = self.evaluate(statement.expression)
            self.environment.add_variable(statement.name, value)
        elif isinstance(statement, AssignmentStatement):
            value = self.evaluate(statement.expression)
            self.environment.update_variable(statement.name, value)
        else:
            raise PebbleRuntimeError(f'Unrecognised statement of type {type(statement)} encountered.')

    def evaluate_binary(self, expression):
        left_value = self.evaluate(expression.left_expression)
        right_value = self.evaluate(expression.right_expression)
        if expression.operator == OperatorType.ADDITION:
            return left_value + right_value
        elif expression.operator == OperatorType.SUBTRACTION:
            return left_value - right_value
        elif expression.operator == OperatorType.MULTIPLICATION:
            return left_value * right_value
        elif expression.operator == OperatorType.DIVISION:
            return left_value / right_value
        else:
            raise PebbleRuntimeError(f'Unrecognised binary operator {expression.operator} encountered.')

    def evaluate_unary(self, expression):
        value = self.evaluate(expression.expression)
        if expression.operator == OperatorType.NEGATE:
            return -value
        elif expression.operator == OperatorType.NOT:
            return not value
        else:
            raise PebbleRuntimeError(f'Unrecognised unary operator {expression.operator} encountered.')
