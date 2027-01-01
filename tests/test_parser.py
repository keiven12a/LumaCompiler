import pytest
from lexer import Lexer
from parser import Parser, ParserError

from ast_nodes import (
    Program,
    VariableDeclaration,
    Assignment,
    PrintStatement,
    Literal,
    BinaryExpression,
    UnaryExpression,
    IfStatement,
    WhileStatement,
    Block,
)


def test_parse_integer_declaration():
    source = "int age = 20;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    assert isinstance(ast, Program)
    assert len(ast.declarations) == 1

    declaration = ast.declarations[0]

    assert isinstance(declaration, VariableDeclaration)
    assert declaration.variable_type == "int"
    assert declaration.name == "age"
    assert isinstance(declaration.initializer, Literal)
    assert declaration.initializer.value == 20


def test_parse_float_declaration():
    source = "float height = 1.75;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    declaration = ast.declarations[0]

    assert declaration.variable_type == "float"
    assert declaration.name == "height"
    assert declaration.initializer.value == 1.75


def test_parse_boolean_declaration():
    source = "bool active = true;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    declaration = ast.declarations[0]

    assert declaration.variable_type == "bool"
    assert declaration.name == "active"
    assert declaration.initializer.value is True


def test_parse_string_declaration():
    source = 'string name = "Luma";'
    ast = Parser(Lexer(source).tokenize()).parse_program()

    declaration = ast.declarations[0]

    assert declaration.variable_type == "string"
    assert declaration.name == "name"
    assert declaration.initializer.value == "Luma"


def test_parse_uninitialized_declaration():
    source = "int count;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    declaration = ast.declarations[0]

    assert declaration.variable_type == "int"
    assert declaration.name == "count"
    assert declaration.initializer is None


def test_parse_multiple_declarations():
    source = "int age = 20; float height = 1.75;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    assert len(ast.declarations) == 2


def test_missing_semicolon():
    source = "int age = 20"

    with pytest.raises(ParserError):
        Parser(Lexer(source).tokenize()).parse_program()


def test_missing_identifier():
    source = "int = 20;"

    with pytest.raises(ParserError):
        Parser(Lexer(source).tokenize()).parse_program()


def test_missing_initializer_value():
    source = "int age = ;"

    with pytest.raises(ParserError):
        Parser(Lexer(source).tokenize()).parse_program()


def test_invalid_declaration_type():
    source = "unknown age = 20;"

    with pytest.raises(ParserError):
        Parser(Lexer(source).tokenize()).parse_program()


def test_parse_addition():
    source = "int total = 10 + 5;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "+"
    assert expression.left.value == 10
    assert expression.right.value == 5


def test_parse_subtraction():
    source = "int result = 10 - 5;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "-"


def test_parse_multiplication():
    source = "int result = 10 * 5;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "*"


def test_operator_precedence():
    source = "int result = 10 + 5 * 2;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert expression.operator == "+"
    assert expression.left.value == 10

    assert isinstance(expression.right, BinaryExpression)
    assert expression.right.operator == "*"
    assert expression.right.left.value == 5
    assert expression.right.right.value == 2


def test_parenthesized_expression():
    source = "int result = (10 + 5) * 2;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "*"

    assert isinstance(expression.left, BinaryExpression)
    assert expression.left.operator == "+"
    assert expression.left.left.value == 10
    assert expression.left.right.value == 5

    assert expression.right.value == 2


def test_nested_parentheses():
    source = "int result = ((10 + 5) * 2);"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "*"
    assert expression.left.operator == "+"
    assert expression.right.value == 2


def test_missing_closing_parenthesis():
    source = "int result = (10 + 5;"
    
    with pytest.raises(ParserError):
        Parser(Lexer(source).tokenize()).parse_program()


def test_parse_unary_minus():
    source = "int temperature = -10;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, UnaryExpression)
    assert expression.operator == "-"
    assert expression.operand.value == 10


def test_parse_logical_not():
    source = "bool result = !true;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, UnaryExpression)
    assert expression.operator == "!"
    assert expression.operand.value is True


def test_parse_nested_unary_operators():
    source = "int result = --10;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, UnaryExpression)
    assert expression.operator == "-"
    assert isinstance(expression.operand, UnaryExpression)
    assert expression.operand.operator == "-"
    assert expression.operand.operand.value == 10


def test_parse_unary_with_parentheses():
    source = "int result = -(5 + 3);"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, UnaryExpression)
    assert expression.operator == "-"
    assert isinstance(expression.operand, BinaryExpression)
    assert expression.operand.operator == "+"


def test_parse_less_than():
    source = "bool result = age < 18;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "<"


def test_parse_greater_than():
    source = "bool result = age > 18;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == ">"


def test_parse_less_equal():
    source = "bool result = age <= 18;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "<="


def test_parse_greater_equal():
    source = "bool result = age >= 18;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == ">="


def test_parse_equal():
    source = "bool result = x == y;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "=="


def test_parse_not_equal():
    source = "bool result = x != y;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "!="


def test_comparison_operator_precedence():
    source = "bool result = age + 5 >= 18;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == ">="

    assert isinstance(expression.left, BinaryExpression)
    assert expression.left.operator == "+"

    assert expression.left.left.name == "age"
    assert expression.left.right.value == 5
    assert expression.right.value == 18

def test_parse_logical_and():
    source = "bool result = true && false;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "&&"


def test_parse_logical_or():
    source = "bool result = true || false;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert isinstance(expression, BinaryExpression)
    assert expression.operator == "||"


def test_logical_and_has_higher_precedence_than_or():
    source = "bool result = true || false && true;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert expression.operator == "||"
    assert expression.right.operator == "&&"


def test_parse_combined_comparison_and_logical_operators():
    source = "bool result = age >= 18 && age <= 60;"
    ast = Parser(Lexer(source).tokenize()).parse_program()

    expression = ast.declarations[0].initializer

    assert expression.operator == "&&"
    assert expression.left.operator == ">="
    assert expression.right.operator == "<="

def test_parse_assignment():
    source = "int age = 20; age = 25;"

    ast = Parser(Lexer(source).tokenize()).parse_program()

    assignment = ast.declarations[1]

    assert isinstance(assignment, Assignment)
    assert assignment.name == "age"
    assert isinstance(assignment.value, Literal)
    assert assignment.value.value == 25


def test_parse_assignment_with_expression():
    source = "int age = 20; age = age + 5;"

    ast = Parser(Lexer(source).tokenize()).parse_program()

    assignment = ast.declarations[1]

    assert isinstance(assignment, Assignment)
    assert assignment.name == "age"
    assert isinstance(assignment.value, BinaryExpression)
    assert assignment.value.operator == "+"


def test_assignment_requires_semicolon():
    source = "int age = 20; age = 25"

    with pytest.raises(ParserError):
        Parser(Lexer(source).tokenize()).parse_program()

def test_parse_print_integer():
    source = "print(25);"

    ast = Parser(Lexer(source).tokenize()).parse_program()

    statement = ast.declarations[0]

    assert isinstance(statement, PrintStatement)
    assert isinstance(statement.expression, Literal)
    assert statement.expression.value == 25


def test_parse_print_string():
    source = 'print("Hello, Luma!");'

    ast = Parser(Lexer(source).tokenize()).parse_program()

    statement = ast.declarations[0]

    assert isinstance(statement, PrintStatement)
    assert isinstance(statement.expression, Literal)
    assert statement.expression.value == "Hello, Luma!"


def test_parse_print_expression():
    source = "print(age + 5);"

    ast = Parser(Lexer(source).tokenize()).parse_program()

    statement = ast.declarations[0]

    assert isinstance(statement, PrintStatement)
    assert isinstance(statement.expression, BinaryExpression)
    assert statement.expression.operator == "+"      

def test_parse_if_statement():
    source = """
    int age = 20;
    if (age >= 18) {
        print(age);
    }
    """

    program = Parser(Lexer(source).tokenize()).parse_program()

    assert isinstance(program.declarations[1], IfStatement)
    assert program.declarations[1].else_branch is None


def test_parse_if_else_statement():
    source = """
    int age = 20;
    if (age >= 18) {
        print(age);
    } else {
        print(0);
    }
    """

    program = Parser(Lexer(source).tokenize()).parse_program()

    statement = program.declarations[1]

    assert isinstance(statement, IfStatement)
    assert isinstance(statement.then_branch, Block)
    assert isinstance(statement.else_branch, Block)


def test_parse_while_statement():
    source = """
    int age = 20;
    while (age < 25) {
        age = age + 1;
    }
    """

    program = Parser(Lexer(source).tokenize()).parse_program()

    statement = program.declarations[1]

    assert isinstance(statement, WhileStatement)
    assert isinstance(statement.body, Block)
    assert len(statement.body.statements) == 1   