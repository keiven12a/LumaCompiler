
from ast_nodes import (
    Program,
    VariableDeclaration,
    Literal,
    Identifier,
)


class ParserError(Exception):
    """Raised when the parser encounters invalid syntax."""
    pass


class Parser:
    TYPE_TOKENS = {
        "INT": "int",
        "FLOAT": "float",
        "BOOL": "bool",
        "STRING": "string",
    }

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        return self.tokens[self.position]

    def advance(self):
        if self.current_token().type != "EOF":
            self.position += 1

    def check(self, token_type):
        return self.current_token().type == token_type

    def expect(self, token_type):
        token = self.current_token()

        if token.type != token_type:
            raise ParserError(
                f"Expected {token_type}, got {token.type} "
                f"at line {token.line}, column {token.column}"
            )

        self.advance()
        return token

    def parse_program(self):
        """Parse a complete Luma program."""
        declarations = []

        while not self.check("EOF"):
            declarations.append(self.parse_variable_declaration())

        return Program(declarations)

    def parse_variable_declaration(self):
        """Parse a variable declaration."""
        token = self.current_token()

        if token.type not in self.TYPE_TOKENS:
            raise ParserError(
                f"Expected a variable type, got {token.type} "
                f"at line {token.line}, column {token.column}"
            )

        variable_type = self.TYPE_TOKENS[token.type]
        self.advance()

        name_token = self.expect("IDENTIFIER")
        initializer = None

        if self.check("ASSIGN"):
            self.advance()
            initializer = self.parse_expression()

        self.expect("SEMICOLON")

        return VariableDeclaration(
            variable_type,
            name_token.value,
            initializer
        )

    def parse_expression(self):
        """Parse a basic expression."""
        token = self.current_token()

        if token.type in (
            "INTEGER",
            "FLOAT_LITERAL",
            "STRING_LITERAL",
            "TRUE",
            "FALSE",
        ):
            self.advance()
            return Literal(token.value)

        if token.type == "IDENTIFIER":
            self.advance()
            return Identifier(token.value)

        raise ParserError(
            f"Expected an expression, got {token.type} "
            f"at line {token.line}, column {token.column}"
        )
