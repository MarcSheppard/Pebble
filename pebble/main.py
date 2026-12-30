from pebble.lexer import Lexer
from pebble.parser import Parser
from pebble.interpreter import Interpreter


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
    filepath = input("filepath to .peb file: ")
    program = get_program_file(filepath)
    lexer = Lexer(program)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    program = parser.parse()
    interpreter = Interpreter()
    interpreter.interpret(program)
    print(interpreter.environment.get_log())
    #print(interpreter.getLog())