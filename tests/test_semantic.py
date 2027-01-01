
import pytest

from lexer import Lexer
from parser import Parser
from semantic import SemanticAnalyzer, SemanticError


def analyze_source(source):
    """Parse and semantically analyze Luma source code."""
    program = Parser(Lexer(source).tokenize()).parse_program()
    analyzer = SemanticAnalyzer()
    analyzer.analyze(program)


def test_valid_variable_declaration():
    analyze_source("int age = 20;")


def test_valid_variable_assignment():
    analyze_source("int age = 20; age = 25;")


def test_valid_arithmetic_expression():
    analyze_source("int result = 10 + 5 * 2;")


def test_valid_float_expression():
    analyze_source("float result = 10.5 + 2.5;")


def test_valid_boolean_expression():
    analyze_source("bool result = 10 > 5;")


def test_valid_string_concatenation():
    analyze_source('string message = "Hello" + " Luma";')


def test_valid_logical_expression():
    analyze_source("bool result = true && false;")


def test_valid_unary_expression():
    analyze_source("bool result = !false;")


def test_reject_string_initializer_for_int():
    with pytest.raises(SemanticError):
        analyze_source('int age = "hello";')


def test_reject_wrong_assignment_type():
    with pytest.raises(SemanticError):
        analyze_source('int age = 20; age = "hello";')


def test_reject_undeclared_variable():
    with pytest.raises(SemanticError):
        analyze_source("age = 20;")


def test_reject_duplicate_variable_declaration():
    with pytest.raises(SemanticError):
        analyze_source("int age = 20; int age = 25;")


def test_reject_invalid_arithmetic_types():
    with pytest.raises(SemanticError):
        analyze_source('int result = "hello" - "world";')


def test_reject_non_boolean_if_condition():
    with pytest.raises(SemanticError):
        analyze_source("if (10) { print(10); }")


def test_reject_non_boolean_while_condition():
    with pytest.raises(SemanticError):
        analyze_source("while (10) { print(10); }")


def test_global_variable_accessible_inside_block():
    analyze_source("""
    int age = 20;

    if (age >= 18) {
        print(age);
    }
    """)


def test_local_variable_not_accessible_outside_block():
    with pytest.raises(SemanticError):
        analyze_source("""
        if (true) {
            int score = 100;
        }

        print(score);
        """)


def test_nested_block_can_access_outer_variable():
    analyze_source("""
    int age = 20;

    if (true) {
        int score = 100;

        if (true) {
            print(age);
            print(score);
        }
    }
    """)


def test_local_variable_can_shadow_global_variable():
    analyze_source("""
    int age = 20;

    if (true) {
        string age = "Luma";
        print(age);
    }

    print(age);
    """)


def test_duplicate_declaration_in_same_scope_rejected():
    with pytest.raises(SemanticError):
        analyze_source("""
        if (true) {
            int score = 100;
            int score = 200;
        }
        """)
