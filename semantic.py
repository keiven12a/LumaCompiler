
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


class SemanticError(Exception):
    """Raised when semantic analysis detects an error."""
    pass


class SymbolTable:
    """Manages nested variable scopes."""

    def __init__(self):
        self.scopes = [{}]

    def enter_scope(self):
        """Create a new nested scope."""
        self.scopes.append({})

    def exit_scope(self):
        """Remove the current scope."""
        if len(self.scopes) == 1:
            raise SemanticError("Cannot exit the global scope.")

        self.scopes.pop()

    def declare(self, name, variable_type):
        """Declare a variable in the current scope."""
        current_scope = self.scopes[-1]

        if name in current_scope:
            raise SemanticError(
                f"Variable '{name}' is already declared "
                f"in this scope."
            )

        current_scope[name] = variable_type

    def lookup(self, name):
        """Find a variable in the current or outer scopes."""
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]

        raise SemanticError(
            f"Variable '{name}' is not declared."
        )


class SemanticAnalyzer:
    """Performs semantic analysis and type checking."""

    def __init__(self):
        self.symbol_table = SymbolTable()

    def analyze(self, program):
        """Analyze a complete Luma program."""

        if not isinstance(program, Program):
            raise SemanticError("Expected a Program node.")

        for statement in program.declarations:
            self.analyze_statement(statement)

    def analyze_statement(self, statement):
        """Analyze an individual statement."""

        if isinstance(statement, VariableDeclaration):
            self.analyze_variable_declaration(statement)

        elif isinstance(statement, Assignment):
            self.analyze_assignment(statement)

        elif isinstance(statement, PrintStatement):
            self.analyze_expression(statement.expression)

        elif isinstance(statement, Block):
            self.analyze_block(statement)

        elif isinstance(statement, IfStatement):
            condition_type = self.analyze_expression(
                statement.condition
            )

            if condition_type != "bool":
                raise SemanticError(
                    "If condition must have type 'bool'."
                )

            self.analyze_statement(statement.then_branch)

            if statement.else_branch is not None:
                self.analyze_statement(statement.else_branch)

        elif isinstance(statement, WhileStatement):
            condition_type = self.analyze_expression(
                statement.condition
            )

            if condition_type != "bool":
                raise SemanticError(
                    "While condition must have type 'bool'."
                )

            self.analyze_statement(statement.body)

        else:
            raise SemanticError(
                f"Unsupported statement: {type(statement).__name__}"
            )

    def analyze_block(self, block):
        """Analyze a block using a new local scope."""

        self.symbol_table.enter_scope()

        try:
            for statement in block.statements:
                self.analyze_statement(statement)
        finally:
            self.symbol_table.exit_scope()

    def analyze_variable_declaration(self, declaration):
        """Check a variable declaration and initializer."""

        self.symbol_table.declare(
            declaration.name,
            declaration.variable_type
        )

        if declaration.initializer is not None:
            initializer_type = self.analyze_expression(
                declaration.initializer
            )

            if initializer_type != declaration.variable_type:
                raise SemanticError(
                    f"Cannot assign type '{initializer_type}' "
                    f"to variable '{declaration.name}' "
                    f"of type '{declaration.variable_type}'."
                )

    def analyze_assignment(self, assignment):
        """Check assignment type compatibility."""

        variable_type = self.symbol_table.lookup(
            assignment.name
        )

        value_type = self.analyze_expression(
            assignment.value
        )

        if variable_type != value_type:
            raise SemanticError(
                f"Cannot assign type '{value_type}' "
                f"to variable '{assignment.name}' "
                f"of type '{variable_type}'."
            )

    def analyze_expression(self, expression):
        """Determine the type of an expression."""

        if isinstance(expression, Literal):
            if isinstance(expression.value, bool):
                return "bool"

            elif isinstance(expression.value, int):
                return "int"

            elif isinstance(expression.value, float):
                return "float"

            elif isinstance(expression.value, str):
                return "string"

            raise SemanticError(
                f"Unsupported literal: {expression.value}"
            )

        elif isinstance(expression, Identifier):
            return self.symbol_table.lookup(expression.name)

        elif isinstance(expression, BinaryExpression):
            left_type = self.analyze_expression(expression.left)
            right_type = self.analyze_expression(expression.right)

            return self.check_binary_operation(
                expression.operator,
                left_type,
                right_type
            )

        elif isinstance(expression, UnaryExpression):
            operand_type = self.analyze_expression(
                expression.operand
            )

            return self.check_unary_operation(
                expression.operator,
                operand_type
            )

        raise SemanticError(
            f"Unsupported expression: {type(expression).__name__}"
        )

    def check_binary_operation(
        self, operator, left_type, right_type
    ):
        """Check binary operator types."""

        numeric_types = ("int", "float")

        if operator in ("+", "-", "*", "/", "%"):

            if operator == "+" and (
                left_type == "string"
                and right_type == "string"
            ):
                return "string"

            if (
                left_type not in numeric_types
                or right_type not in numeric_types
            ):
                raise SemanticError(
                    f"Operator '{operator}' cannot be used "
                    f"with types '{left_type}' and '{right_type}'."
                )

            if operator == "/":
                return "float"

            if "float" in (left_type, right_type):
                return "float"

            return "int"

        elif operator in ("<", "<=", ">", ">="):
            if (
                left_type not in numeric_types
                or right_type not in numeric_types
            ):
                raise SemanticError(
                    f"Operator '{operator}' requires numeric operands."
                )

            return "bool"

        elif operator in ("==", "!="):
            if left_type != right_type:
                raise SemanticError(
                    f"Cannot compare types '{left_type}' "
                    f"and '{right_type}'."
                )

            return "bool"

        elif operator in ("&&", "||"):
            if left_type != "bool" or right_type != "bool":
                raise SemanticError(
                    f"Operator '{operator}' requires boolean operands."
                )

            return "bool"

        raise SemanticError(
            f"Unknown binary operator: '{operator}'."
        )

    def check_unary_operation(self, operator, operand_type):
        """Check unary operator types."""

        if operator == "-":
            if operand_type not in ("int", "float"):
                raise SemanticError(
                    "Unary '-' requires a numeric operand."
                )

            return operand_type

        elif operator == "!":
            if operand_type != "bool":
                raise SemanticError(
                    "Unary '!' requires a boolean operand."
                )

            return "bool"

        raise SemanticError(
            f"Unknown unary operator: '{operator}'."
        )
