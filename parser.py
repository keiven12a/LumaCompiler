
from ast_nodes import (
    Program,
    VariableDeclaration,
    Assignment,
    PrintStatement,
    Literal,
    Identifier,
    BinaryExpression,
    UnaryExpression,
    Block,
    IfStatement,
    WhileStatement,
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

    # -------------------------------
    # Program and statement parsing
    # -------------------------------

    def parse_program(self):
        """Parse a complete Luma program."""
        declarations = []

        while not self.check("EOF"):
            declarations.append(self.parse_statement())

        return Program(declarations)

    def parse_statement(self):
        """Parse a single Luma statement."""

        if self.current_token().type in self.TYPE_TOKENS:
            return self.parse_variable_declaration()

        elif self.check("IDENTIFIER"):
            return self.parse_assignment()

        elif self.check("PRINT"):
            return self.parse_print_statement()

        elif self.check("IF"):
            return self.parse_if_statement()

        elif self.check("WHILE"):
            return self.parse_while_statement()

        else:
            token = self.current_token()
            raise ParserError(
                f"Unexpected token {token.type} "
                f"at line {token.line}, column {token.column}"
            )

    # -------------------------------
    # Variable declarations
    # -------------------------------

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

    # -------------------------------
    # Assignment statements
    # -------------------------------

    def parse_assignment(self):
        """Parse a variable assignment."""
        name_token = self.expect("IDENTIFIER")

        self.expect("ASSIGN")

        value = self.parse_expression()

        self.expect("SEMICOLON")

        return Assignment(name_token.value, value)

    # -------------------------------
    # Print statements
    # -------------------------------

    def parse_print_statement(self):
        """Parse a print statement."""
        self.expect("PRINT")
        self.expect("LPAREN")

        expression = self.parse_expression()

        self.expect("RPAREN")
        self.expect("SEMICOLON")

        return PrintStatement(expression)

    # -------------------------------
    # Block parsing
    # -------------------------------

    def parse_block(self):
        """Parse a block containing multiple statements."""
        self.expect("LBRACE")

        statements = []

        while not self.check("RBRACE"):
            if self.check("EOF"):
                token = self.current_token()
                raise ParserError(
                    f"Expected RBRACE, got EOF "
                    f"at line {token.line}, column {token.column}"
                )

            statements.append(self.parse_statement())

        self.expect("RBRACE")

        return Block(statements)

    # -------------------------------
    # If / Else statements
    # -------------------------------

    def parse_if_statement(self):
        """Parse an if/else statement."""
        self.expect("IF")

        self.expect("LPAREN")
        condition = self.parse_expression()
        self.expect("RPAREN")

        then_branch = self.parse_block()

        else_branch = None

        if self.check("ELSE"):
            self.advance()
            else_branch = self.parse_block()

        return IfStatement(
            condition,
            then_branch,
            else_branch
        )

    # -------------------------------
    # While loops
    # -------------------------------

    def parse_while_statement(self):
        """Parse a while loop."""
        self.expect("WHILE")

        self.expect("LPAREN")
        condition = self.parse_expression()
        self.expect("RPAREN")

        body = self.parse_block()

        return WhileStatement(condition, body)

    # -------------------------------
    # Expression parsing
    # -------------------------------

    def parse_expression(self):
        """Parse logical expressions."""
        return self.parse_logical_or()

    def parse_logical_or(self):
        """Parse logical OR expressions."""
        left = self.parse_logical_and()

        while self.check("OR"):
            operator = self.current_token().value
            self.advance()
            right = self.parse_logical_and()
            left = BinaryExpression(left, operator, right)

        return left

    def parse_logical_and(self):
        """Parse logical AND expressions."""
        left = self.parse_comparison()

        while self.check("AND"):
            operator = self.current_token().value
            self.advance()
            right = self.parse_comparison()
            left = BinaryExpression(left, operator, right)

        return left

    def parse_comparison(self):
        """Parse comparison operators."""
        left = self.parse_additive()

        while (
            self.check("LESS")
            or self.check("GREATER")
            or self.check("LESS_EQUAL")
            or self.check("GREATER_EQUAL")
            or self.check("EQUAL")
            or self.check("NOT_EQUAL")
        ):
            operator = self.current_token().value
            self.advance()
            right = self.parse_additive()
            left = BinaryExpression(left, operator, right)

        return left

    def parse_additive(self):
        """Parse addition and subtraction."""
        left = self.parse_multiplicative()

        while self.check("PLUS") or self.check("MINUS"):
            operator = self.current_token().value
            self.advance()
            right = self.parse_multiplicative()
            left = BinaryExpression(left, operator, right)

        return left

    def parse_multiplicative(self):
        """Parse multiplication, division, and modulo."""
        left = self.parse_unary()

        while (
            self.check("MULTIPLY")
            or self.check("DIVIDE")
            or self.check("MODULO")
        ):
            operator = self.current_token().value
            self.advance()
            right = self.parse_unary()
            left = BinaryExpression(left, operator, right)

        return left

    def parse_unary(self):
        """Parse unary minus and logical NOT."""
        if self.check("MINUS") or self.check("NOT"):
            operator = self.current_token().value
            self.advance()
            operand = self.parse_unary()
            return UnaryExpression(operator, operand)

        return self.parse_primary()

    def parse_primary(self):
        """Parse literals, identifiers, and parenthesized expressions."""
        token = self.current_token()

        if self.check("LPAREN"):
            self.advance()
            expression = self.parse_expression()
            self.expect("RPAREN")
            return expression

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
