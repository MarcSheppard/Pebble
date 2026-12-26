Pebble

Pebble is a small interpreted programming language written in Python, developed as a project to explore the fundamentals of programming language design and implementation.

The project is built from the ground up, with the aim of creating a simple but functional language while developing a deeper understanding of lexing, parsing, abstract syntax trees and interpretation.

Project Goals

The aim is to build a static typed language with a straightforward syntax and a small set of familiar programming constructs.

Planned language features include:

Variables and basic data types (numbers, strings and booleans)

Arithmetic, comparison and logical operators

Conditional statements (if / else)

Loops (while)

Functions, parameters and return values

Recursion and lexical scoping

Built-in functions such as print

Meaningful syntax and runtime error reporting

Architecture

Pebble follows a traditional interpreter architecture:

Source Code
    |
    v
   Lexer
    |
    v
  Tokens
    |
    v
   Parser
    |
    v
Abstract Syntax Tree (AST)
    |
    v
 Interpreter
    |
    v
  Output

Components

Lexer: Converts source code into a sequence of tokens.

Parser: Uses recursive descent to analyse the token sequence and construct an abstract syntax tree.

Abstract Syntax Tree: Represents the structure of the source program.

Interpreter: Evaluates the syntax tree and executes the program.

Technology

Python 3.11+

Standard Python library

unittest for automated testing

Project Structure

pebble/
├── pebble/
│   ├── main.py
│   ├── lexer.py
│   ├── tokens.py
│   ├── parser.py
│   ├── expressions.py
│   ├── statements.py
│   ├── interpreter.py
│   └── environment.py
├── tests/
├── examples/
├── README.md
└── pyproject.toml

Note: Some components are planned and may not yet be implemented.

Running the Project

Clone the repository:

git clone https://github.com/YOUR-USERNAME/pebble.git
cd pebble

Run the automated tests:

python -m unittest discover -s tests -v

Instructions for running Pebble programs will be added as the command-line interface is developed.

Development Status

Pebble is actively under development.

Current work focuses on building the lexer and recursive-descent parser, including operator precedence, expression parsing and abstract syntax tree construction.

Future milestones include statement parsing, variable environments, control flow, functions, interpretation and improved error handling.

Motivation

This project is an opportunity to revisit core programming concepts and apply them to a practical software engineering challenge.

Rather than relying on an existing parsing framework or interpreter, Pebble is being developed incrementally to explore how programming languages work internally.