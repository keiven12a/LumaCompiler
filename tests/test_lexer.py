
from lexer import Lexer, LexerError


def test_variable_declaration():
    source = "int age = 20;"

    tokens = Lexer(source).tokenize()

    expected = [
        "INT",
        "IDENTIFIER",
        "ASSIGN",
        "INTEGER",
        "SEMICOLON",
        "EOF",
    ]

    actual = [token.type for token in tokens]

    assert actual == expected


def test_arithmetic_expression():
    source = "10 + 5 * 2;"

    tokens = Lexer(source).tokenize()

    expected = [
        "INTEGER",
        "PLUS",
        "INTEGER",
        "MULTIPLY",
        "INTEGER",
        "SEMICOLON",
        "EOF",
    ]

    actual = [token.type for token in tokens]

    assert actual == expected


def test_boolean_literals():
    source = "true false"

    tokens = Lexer(source).tokenize()

    assert tokens[0].type == "TRUE"
    assert tokens[1].type == "FALSE"


def test_string_literal():
    source = '"Hello Luma"'

    tokens = Lexer(source).tokenize()

    assert tokens[0].type == "STRING_LITERAL"
    assert tokens[0].value == "Hello Luma"


def test_comments():
    source = """
    // This is a comment
    int age = 20;
    """

    tokens = Lexer(source).tokenize()

    assert [token.type for token in tokens] == [
        "INT",
        "IDENTIFIER",
        "ASSIGN",
        "INTEGER",
        "SEMICOLON",
        "EOF",
    ]


def test_longest_match():
    source = "a == b && c >= d"

    tokens = Lexer(source).tokenize()

    actual = [token.type for token in tokens]

    assert actual == [
        "IDENTIFIER",
        "EQUAL",
        "IDENTIFIER",
        "AND",
        "IDENTIFIER",
        "GREATER_EQUAL",
        "IDENTIFIER",
        "EOF",
    ]


def test_invalid_character():
    source = "int age = 20 @;"

    try:
        Lexer(source).tokenize()
        assert False, "Expected LexerError"
    except LexerError:
        pass

def test_unterminated_string():
    source = '"Hello Luma'

    try:
        Lexer(source).tokenize()
        assert False, "Expected LexerError for unterminated string"
    except LexerError:
        pass


def test_newline_inside_string():
    source = '"Hello\nLuma"'

    try:
        Lexer(source).tokenize()
        assert False, "Expected LexerError for newline inside string"
    except LexerError:
        pass


def test_malformed_float():
    source = "12.abc"

    try:
        Lexer(source).tokenize()
        assert False, "Expected LexerError for malformed float"
    except LexerError:
        pass


def test_identifiers_with_underscores():
    source = "student_name _total first_name age_2026"

    tokens = Lexer(source).tokenize()

    expected_values = [
        "student_name",
        "_total",
        "first_name",
        "age_2026",
    ]

    actual_values = [token.value for token in tokens[:-1]]

    assert actual_values == expected_values
    assert all(token.type == "IDENTIFIER" for token in tokens[:-1])


def test_token_line_and_column_tracking():
    source = "int age = 20;\nfloat height = 1.75;"

    tokens = Lexer(source).tokenize()

    # Check the first token
    assert tokens[0].type == "INT"
    assert tokens[0].line == 1
    assert tokens[0].column == 1

    # Check the second-line token
    assert tokens[5].type == "FLOAT"
    assert tokens[5].line == 2
    assert tokens[5].column == 1


def test_invalid_character_error_location():
    source = "int age = 20;\n@"

    try:
        Lexer(source).tokenize()
        assert False, "Expected LexerError"
    except LexerError as error:
        assert "line 2" in str(error)
        assert "column 1" in str(error)


def test_all_operators():
    source = "+ - * / % = == != < <= > >= && || ! ->"

    tokens = Lexer(source).tokenize()

    expected = [
        "PLUS",
        "MINUS",
        "MULTIPLY",
        "DIVIDE",
        "MODULO",
        "ASSIGN",
        "EQUAL",
        "NOT_EQUAL",
        "LESS",
        "LESS_EQUAL",
        "GREATER",
        "GREATER_EQUAL",
        "AND",
        "OR",
        "NOT",
        "ARROW",
        "EOF",
    ]

    actual = [token.type for token in tokens]

    assert actual == expected


def test_all_reserved_keywords():
    source = "fn int float bool string void if else while return print true false"

    tokens = Lexer(source).tokenize()

    expected = [
        "FN",
        "INT",
        "FLOAT",
        "BOOL",
        "STRING",
        "VOID",
        "IF",
        "ELSE",
        "WHILE",
        "RETURN",
        "PRINT",
        "TRUE",
        "FALSE",
        "EOF",
    ]

    actual = [token.type for token in tokens]

    assert actual == expected


def test_keyword_prefixes_are_identifiers():
    source = "integer whileLoop printable"

    tokens = Lexer(source).tokenize()

    assert [token.type for token in tokens] == [
        "IDENTIFIER",
        "IDENTIFIER",
        "IDENTIFIER",
        "EOF",
    ]

def test_whitespace_is_ignored():
    source = "int    age\t=\t20;"
    tokens = Lexer(source).tokenize()

    expected_types = [
        "INT",
        "IDENTIFIER",
        "ASSIGN",
        "INTEGER",
        "SEMICOLON",
        "EOF",
    ]

    assert [token.type for token in tokens] == expected_types


def test_multiple_lines():
    source = "int age = 20;\nfloat height = 1.75;"
    tokens = Lexer(source).tokenize()

    expected_types = [
        "INT",
        "IDENTIFIER",
        "ASSIGN",
        "INTEGER",
        "SEMICOLON",
        "FLOAT",
        "IDENTIFIER",
        "ASSIGN",
        "FLOAT_LITERAL",
        "SEMICOLON",
        "EOF",
    ]

    assert [token.type for token in tokens] == expected_types


def test_empty_input():
    source = ""
    tokens = Lexer(source).tokenize()

    assert len(tokens) == 1
    assert tokens[0].type == "EOF"


def test_only_comments():
    source = "// This is a comment\n// Another comment"
    tokens = Lexer(source).tokenize()

    assert len(tokens) == 1
    assert tokens[0].type == "EOF"