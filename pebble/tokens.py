from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    IDENTIFIER = auto()
    NUMBER = auto()
    BOOLEAN = auto()
    STRING = auto()
    SET_EQUAL = auto()
    ADDITION = auto()
    SUBTRACTION = auto()
    MULTIPLICATION = auto()
    DIVISION = auto()
    EQUAL = auto()
    NOT_EQUAL = auto()
    SMALLER_THAN = auto()
    SMALLER_THAN_OR_EQUAL = auto()
    GREATER_THAN = auto()
    GREATER_THAN_OR_EQUAL = auto()
    NOT = auto()
    AND = auto()
    OR = auto()
    XOR = auto()
    LEFT_BRACKET = auto()
    RIGHT_BRACKET = auto()
    END_OF_LINE = auto()
    EOF = auto()
    PRINT = auto()
    TYPE_NUMBER = auto()
    TYPE_STRING = auto()
    TYPE_BOOLEAN = auto()


@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int
