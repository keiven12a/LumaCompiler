
from dataclasses import dataclass


# ==========================================
# 1. TOKEN STRUCTURE
# ==========================================

@dataclass
class Token:
    type: str
    value: object
    line: int
    column: int

    def __repr__(self):
        return (
            f"Token({self.type}, {self.value!r}, "
            f"line={self.line}, column={self.column})"
        )


# ==========================================
# 2. LEXER ERROR
# ==========================================

class LexerError(Exception):
    pass


# ==========================================
# 3. LEXER CLASS
# ==========================================

class Lexer:

    # Reserved keywords
    KEYWORDS = {
        "fn": "FN",
        "int": "INT",
        "float": "FLOAT",
        "bool": "BOOL",
        "string": "STRING",
        "void": "VOID",
        "if": "IF",
        "else": "ELSE",
        "while": "WHILE",
        "return": "RETURN",
        "print": "PRINT",
        "true": "TRUE",
        "false": "FALSE",
    }

    # Two-character operators
    TWO_CHARACTER_TOKENS = {
        "==": "EQUAL",
        "!=": "NOT_EQUAL",
        "<=": "LESS_EQUAL",
        ">=": "GREATER_EQUAL",
        "&&": "AND",
        "||": "OR",
        "->": "ARROW",
    }

    # One-character operators and punctuation
    ONE_CHARACTER_TOKENS = {
        "+": "PLUS",
        "-": "MINUS",
        "*": "MULTIPLY",
        "/": "DIVIDE",
        "%": "MODULO",
        "=": "ASSIGN",
        "<": "LESS",
        ">": "GREATER",
        "!": "NOT",
        "(": "LPAREN",
        ")": "RPAREN",
        "{": "LBRACE",
        "}": "RBRACE",
        ",": "COMMA",
        ":": "COLON",
        ";": "SEMICOLON",
    }

    def __init__(self, source_code):
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1

    # ======================================
    # 4. CHARACTER HANDLING
    # ======================================

    def current_char(self):
        if self.position >= len(self.source):
            return None

        return self.source[self.position]

    def peek(self):
        next_position = self.position + 1

        if next_position >= len(self.source):
            return None

        return self.source[next_position]

    def advance(self):
        char = self.current_char()

        if char is None:
            return None

        self.position += 1

        if char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        return char

    # ======================================
    # 5. WHITESPACE
    # ======================================

    def skip_whitespace(self):
        while self.current_char() is not None:
            if self.current_char().isspace():
                self.advance()
            else:
                break

    # ======================================
    # 6. COMMENTS
    # ======================================

    def skip_comment(self):
        while (
            self.current_char() is not None
            and self.current_char() != "\n"
        ):
            self.advance()

    # ======================================
    # 7. IDENTIFIERS AND KEYWORDS
    # ======================================

    def read_identifier(self):
        start_line = self.line
        start_column = self.column

        value = ""

        while self.current_char() is not None:
            char = self.current_char()

            if char.isascii() and (
                char.isalnum() or char == "_"
            ):
                value += self.advance()
            else:
                break

        token_type = self.KEYWORDS.get(
            value, "IDENTIFIER"
        )

        if value == "true":
            token_value = True
        elif value == "false":
            token_value = False
        else:
            token_value = value

        return Token(
            token_type,
            token_value,
            start_line,
            start_column
        )

    # ======================================
    # 8. NUMBERS
    # ======================================

    def read_number(self):
        start_line = self.line
        start_column = self.column

        number = ""

        while (
            self.current_char() is not None
            and self.current_char().isascii()
            and self.current_char().isdigit()
        ):
            number += self.advance()

        # Check for floating-point number
        if self.current_char() == ".":
            if self.peek() is None or not (
                self.peek().isascii()
                and self.peek().isdigit()
            ):
                raise LexerError(
                    f"Malformed floating-point number "
                    f"at line {self.line}, "
                    f"column {self.column}"
                )

            number += self.advance()

            while (
                self.current_char() is not None
                and self.current_char().isascii()
                and self.current_char().isdigit()
            ):
                number += self.advance()

            return Token(
                "FLOAT_LITERAL",
                float(number),
                start_line,
                start_column
            )

        return Token(
            "INTEGER",
            int(number),
            start_line,
            start_column
        )

    # ======================================
    # 9. STRING LITERALS
    # ======================================

    def read_string(self):
        start_line = self.line
        start_column = self.column

        self.advance()  # Skip opening quotation mark

        value = ""

        while self.current_char() is not None:
            char = self.current_char()

            if char == '"':
                self.advance()

                return Token(
                    "STRING_LITERAL",
                    value,
                    start_line,
                    start_column
                )

            if char == "\n":
                raise LexerError(
                    f"Newline inside string literal "
                    f"at line {self.line}, "
                    f"column {self.column}"
                )

            value += self.advance()

        raise LexerError(
            f"Unterminated string literal "
            f"at line {start_line}, "
            f"column {start_column}"
        )

    # ======================================
    # 10. TOKENIZATION
    # ======================================

    def tokenize(self):
        tokens = []

        while self.current_char() is not None:

            char = self.current_char()

            # Ignore whitespace
            if char.isspace():
                self.skip_whitespace()
                continue

            # Ignore single-line comments
            if char == "/" and self.peek() == "/":
                self.skip_comment()
                continue

            start_line = self.line
            start_column = self.column

            # Identifiers and keywords
            if char.isascii() and (
                char.isalpha() or char == "_"
            ):
                tokens.append(self.read_identifier())
                continue

            # Integer and floating-point numbers
            if char.isascii() and char.isdigit():
                tokens.append(self.read_number())
                continue

            # String literals
            if char == '"':
                tokens.append(self.read_string())
                continue

            # Check two-character operators first
            two_chars = char + (self.peek() or "")

            if two_chars in self.TWO_CHARACTER_TOKENS:
                token_type = self.TWO_CHARACTER_TOKENS[
                    two_chars
                ]

                self.advance()
                self.advance()

                tokens.append(
                    Token(
                        token_type,
                        two_chars,
                        start_line,
                        start_column
                    )
                )
                continue

            # Check one-character operators and punctuation
            if char in self.ONE_CHARACTER_TOKENS:
                token_type = self.ONE_CHARACTER_TOKENS[char]

                self.advance()

                tokens.append(
                    Token(
                        token_type,
                        char,
                        start_line,
                        start_column
                    )
                )
                continue

            # Invalid character
            raise LexerError(
                f"Unexpected character {char!r} "
                f"at line {self.line}, "
                f"column {self.column}"
            )

        # Add end-of-file token
        tokens.append(
            Token(
                "EOF",
                None,
                self.line,
                self.column
            )
        )

        return tokens
