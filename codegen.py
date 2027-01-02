
from ast_nodes import (
    Program,
    VariableDeclaration,
    Assignment,
    Identifier,
    Literal,
    BinaryExpression,
    UnaryExpression,
    PrintStatement,
    Block,
    IfStatement,
    WhileStatement,
)


class CodeGenerator:
    """Generates Python code from a Luma AST."""

    def __init__(self):
        self.indent_level = 0
        self.output = []

    def generate(self, program):
        """Generate Python code for a complete program."""

        if not isinstance(program, Program):
            raise TypeError("Expected a Program node.")

        self.output = []
        self.indent_level = 0

        for statement in program.declarations:
            self.generate_statement(statement)

        return "\n".join(self.output)

    def emit(self, code):
        """Add an indented line to the output."""

        indentation = "    " * self.indent_level
        self.output.append(indentation + code)

    def generate_statement(self, statement):
        """Generate Python code for a statement."""

        if isinstance(statement, VariableDeclaration):
            self.generate_variable_declaration(statement)

        elif isinstance(statement, Assignment):
            self.generate_assignment(statement)

        elif isinstance(statement, PrintStatement):
            expression = self.generate_expression(
                statement.expression
            )
            self.emit(f"print({expression})")

        elif isinstance(statement, Block):
            for child in statement.statements:
                self.generate_statement(child)

        elif isinstance(statement, IfStatement):
            self.generate_if_statement(statement)

        elif isinstance(statement, WhileStatement):
            self.generate_while_statement(statement)

        else:
            raise TypeError(
                f"Unsupported statement: {type(statement).__name__}"
            )

    def generate_variable_declaration(self, declaration):
        """Generate Python code for a variable declaration."""

        if declaration.initializer is None:
            default_values = {
                "int": "0",
                "float": "0.0",
                "bool": "False",
                "string": '""',
            }

            value = default_values.get(declaration.variable_type)

            if value is None:
                raise TypeError(
                    f"Unsupported type: {declaration.variable_type}"
                )
        else:
            value = self.generate_expression(
                declaration.initializer
            )

        self.emit(f"{declaration.name} = {value}")

    def generate_assignment(self, assignment):
        """Generate Python code for an assignment."""

        value = self.generate_expression(assignment.value)
        self.emit(f"{assignment.name} = {value}")

    def generate_if_statement(self, statement):
        """Generate Python code for an if/else statement."""

        condition = self.generate_expression(statement.condition)

        self.emit(f"if {condition}:")
        self.indent_level += 1

        self.generate_statement(statement.then_branch)

        self.indent_level -= 1

        if statement.else_branch is not None:
            self.emit("else:")
            self.indent_level += 1

            self.generate_statement(statement.else_branch)

            self.indent_level -= 1

    def generate_while_statement(self, statement):
        """Generate Python code for a while loop."""

        condition = self.generate_expression(statement.condition)

        self.emit(f"while {condition}:")
        self.indent_level += 1

        self.generate_statement(statement.body)

        self.indent_level -= 1

    def generate_expression(self, expression):
        """Generate Python code for an expression."""

        if isinstance(expression, Literal):
            return repr(expression.value)

        elif isinstance(expression, Identifier):
            return expression.name

        elif isinstance(expression, BinaryExpression):
            left = self.generate_expression(expression.left)
            right = self.generate_expression(expression.right)

            operator_map = {
                "&&": "and",
                "||": "or",
                "==": "==",
                "!=": "!=",
                "<": "<",
                "<=": "<=",
                ">": ">",
                ">=": ">=",
                "+": "+",
                "-": "-",
                "*": "*",
                "/": "/",
                "%": "%",
            }

            operator = operator_map.get(expression.operator)

            if operator is None:
                raise TypeError(
                    f"Unsupported binary operator: {expression.operator}"
                )

            return f"({left} {operator} {right})"

        elif isinstance(expression, UnaryExpression):
            operand = self.generate_expression(expression.operand)

            operator_map = {
                "!": "not ",
                "-": "-",
            }

            operator = operator_map.get(expression.operator)

            if operator is None:
                raise TypeError(
                    f"Unsupported unary operator: {expression.operator}"
                )

            return f"({operator}{operand})"

        raise TypeError(
            f"Unsupported expression: {type(expression).__name__}"
        )
