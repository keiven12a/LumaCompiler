
from lexer import Lexer
from parser import Parser
from codegen import CodeGenerator


def generate_source(source):
    """Parse Luma source and generate Python code."""
    program = Parser(Lexer(source).tokenize()).parse_program()
    return CodeGenerator().generate(program)


def test_generate_variable_declaration():
    result = generate_source("int age = 20;")
    assert result == "age = 20"


def test_generate_uninitialized_variable():
    result = generate_source("int count;")
    assert result == "count = 0"


def test_generate_assignment():
    result = generate_source("int age = 20; age = 25;")

    assert result == "age = 20\nage = 25"


def test_generate_print_statement():
    result = generate_source('print("Hello Luma");')
    assert result == "print('Hello Luma')"


def test_generate_arithmetic_expression():
    result = generate_source("int result = 10 + 5;")
    assert result == "result = (10 + 5)"


def test_generate_logical_expression():
    result = generate_source("bool result = true && false;")
    assert result == "result = (True and False)"


def test_generate_if_statement():
    result = generate_source("""
    if (true) {
        print(10);
    }
    """)

    expected = (
        "if True:\n"
        "    print(10)"
    )

    assert result == expected


def test_generate_if_else_statement():
    result = generate_source("""
    if (true) {
        print(10);
    } else {
        print(20);
    }
    """)

    expected = (
        "if True:\n"
        "    print(10)\n"
        "else:\n"
        "    print(20)"
    )

    assert result == expected


def test_generate_while_statement():
    result = generate_source("""
    int count = 0;

    while (count < 3) {
        count = count + 1;
    }
    """)

    expected = (
        "count = 0\n"
        "while (count < 3):\n"
        "    count = (count + 1)"
    )

    assert result == expected


def test_generate_nested_blocks():
    result = generate_source("""
    if (true) {
        while (false) {
            print(1);
        }
    }
    """)

    expected = (
        "if True:\n"
        "    while False:\n"
        "        print(1)"
    )

    assert result == expected
