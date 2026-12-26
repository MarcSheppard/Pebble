from lexer import *
from parser import *


def get_program_file(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            program = file.read().strip()
            if len(program) == 0:
                print("Error file is empty.")
            else:
                return program
    except FileNotFoundError:
        print("Error file cannot be found.")
    return None


if __name__ == '__main__':
    #filepath = input("filepath to .peb file: ")
    #program = get_program_file(filepath)
    #print(program)
    #lexer = Lexer(program)
    #tokens = lexer.tokenize()
    #print(len(tokens))

    program = "12 + 3 * 4 - 2 == 13 + 4"
    lexer = Lexer(program)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    expression = parser.parse_expression()
    print("TEST")