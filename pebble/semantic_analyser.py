from pebble.parser import *
from pebble.pebble_error import PebbleSemanticError

OPERATOR_RETURN_DATATYPE_MAP = {OperatorType.SMALLER_THAN: VariableType.BOOLEAN,
                                OperatorType.SMALLER_THAN_OR_EQUAL: VariableType.BOOLEAN,
                                OperatorType.BIGGER_THAN: VariableType.BOOLEAN,
                                OperatorType.BIGGER_THAN_OR_EQUAL: VariableType.BOOLEAN,
                                OperatorType.EQUAL: VariableType.BOOLEAN,
                                OperatorType.NOT_EQUAL: VariableType.BOOLEAN,
                                OperatorType.AND_COMPARISON: VariableType.BOOLEAN,
                                OperatorType.OR_COMPARISON: VariableType.BOOLEAN,
                                OperatorType.XOR_COMPARISON: VariableType.BOOLEAN,
                                OperatorType.NOT: VariableType.BOOLEAN,
                                OperatorType.ADDITION: VariableType.NUMBER,
                                OperatorType.SUBTRACTION: VariableType.NUMBER,
                                OperatorType.MULTIPLICATION: VariableType.NUMBER,
                                OperatorType.DIVISION: VariableType.NUMBER,
                                OperatorType.NEGATE: VariableType.NUMBER}

OPERATOR_INPUT_DATATYPE_MAP = {OperatorType.SMALLER_THAN: [VariableType.NUMBER],
                               OperatorType.SMALLER_THAN_OR_EQUAL: [VariableType.NUMBER],
                               OperatorType.BIGGER_THAN: [VariableType.NUMBER],
                               OperatorType.BIGGER_THAN_OR_EQUAL: [VariableType.NUMBER],
                               OperatorType.EQUAL: [VariableType.NUMBER, VariableType.BOOLEAN, VariableType.STRING],
                               OperatorType.NOT_EQUAL: [VariableType.NUMBER, VariableType.BOOLEAN, VariableType.STRING],
                               OperatorType.AND_COMPARISON: [VariableType.BOOLEAN],
                               OperatorType.OR_COMPARISON: [VariableType.BOOLEAN],
                               OperatorType.XOR_COMPARISON: [VariableType.BOOLEAN],
                               OperatorType.NOT: [VariableType.BOOLEAN],
                               OperatorType.ADDITION: [VariableType.NUMBER],
                               OperatorType.SUBTRACTION: [VariableType.NUMBER],
                               OperatorType.MULTIPLICATION: [VariableType.NUMBER],
                               OperatorType.DIVISION: [VariableType.NUMBER],
                               OperatorType.NEGATE: [VariableType.NUMBER]}


class SemanticAnalyser:
    def __init__(self):
        self.defined_variables = {}  # a map of variable names to their datatype

    def analyse(self, program):
        for statement in program.statements:
            self.validate_expression(statement.expression)
            if isinstance(statement, VariableDefinitionStatement):
                self.check_variable_type_mismatch(statement, statement.type)
                self.defined_variables[statement.name] = statement.type
            elif isinstance(statement, AssignmentStatement):
                if statement.name not in self.defined_variables:
                    raise PebbleSemanticError(f"Undeclared variable {statement.name} being assigned, on line "
                                              f"{statement.line}, column {statement.column}.")
                variable_type = self.defined_variables[statement.name]
                self.check_variable_type_mismatch(statement, variable_type)

    # checks if the expression doesn't contain any variables that haven't been declared,
    # and that operators receive the correct datatypes and raises an error if so
    def validate_expression(self, expression):
        if isinstance(expression, BinaryExpression):
            self.validate_expression(expression.left_expression)
            self.validate_expression(expression.right_expression)
            expected_datatypes = OPERATOR_INPUT_DATATYPE_MAP[expression.operator]
            if self.get_expression_datatype(expression.left_expression) not in expected_datatypes or \
                    self.get_expression_datatype(expression.right_expression) not in expected_datatypes:
                raise PebbleSemanticError(f"Operator {expression.operator} receives invalid datatype(s) as input, "
                                          f"on line {expression.line}, column {expression.column}")
        elif isinstance(expression, UnaryExpression):
            self.validate_expression(expression.expression)
            expected_datatypes = OPERATOR_INPUT_DATATYPE_MAP[expression.operator]
            if self.get_expression_datatype(expression.expression) not in expected_datatypes:
                raise PebbleSemanticError(f"Operator {expression.operator} receives invalid datatype(s) as input, "
                                          f"on line {expression.line}, column {expression.column}")
        elif isinstance(expression, VariableExpression):
            if expression.name not in self.defined_variables:
                raise PebbleSemanticError(f"Undeclared variable {expression.name} encountered.")

    # returns datatype of the value returned by the expression. (assumes expression is valid)
    def get_expression_datatype(self, expression):
        if isinstance(expression, BinaryExpression):
            return OPERATOR_RETURN_DATATYPE_MAP[expression.operator]
        elif isinstance(expression, UnaryExpression):
            return OPERATOR_RETURN_DATATYPE_MAP[expression.operator]
        elif isinstance(expression, NumberExpression):
            return VariableType.NUMBER
        elif isinstance(expression, BooleanExpression):
            return VariableType.BOOLEAN
        elif isinstance(expression, StringExpression):
            return VariableType.STRING
        elif isinstance(expression, VariableExpression):
            return self.defined_variables[expression.name]

    # checks for if a variable type matches the assignment type, and raises an error if there is a mismatch
    def check_variable_type_mismatch(self, statement, variable_type):
        expression_type = self.get_expression_datatype(statement.expression)
        if variable_type != expression_type:
            raise PebbleSemanticError(f"Variable {statement.name} of type {variable_type} doesn't match "
                                      f"declared value of type {expression_type}, on line {statement.line}, "
                                      f"column {statement.column}.")
