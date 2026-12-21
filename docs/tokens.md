# Luma Programming Language — Token Specification

## 1. Introduction

This document defines the tokens recognized by the Luma lexical analyzer (lexer).

A token is a meaningful unit of source code, such as a keyword, identifier, number, operator, or punctuation symbol.

The lexer reads Luma source code character by character and converts it into a sequence of tokens for the parser.

## 2. Token Categories

Luma supports the following token categories:

1. Keywords
2. Identifiers
3. Integer literals
4. Floating-point literals
5. String literals
6. Boolean literals
7. Operators
8. Punctuation symbols
9. End-of-file token

## 3. Keywords

Keywords are reserved words with special meanings in Luma. They cannot be used as ordinary variable or function names.

| Keyword | Token Type | Purpose |
|---|---|---|
| `fn` | FN | Declares a function |
| `int` | INT | Integer data type |
| `float` | FLOAT | Floating-point data type |
| `bool` | BOOL | Boolean data type |
| `string` | STRING | String data type |
| `void` | VOID | Function with no return value |
| `if` | IF | Conditional statement |
| `else` | ELSE | Alternative conditional branch |
| `while` | WHILE | Loop statement |
| `return` | RETURN | Returns a function value |
| `print` | PRINT | Built-in output statement |
| `true` | TRUE | Boolean true literal |
| `false` | FALSE | Boolean false literal |

## 4. Identifiers

Identifiers are names used for variables and functions.

Rules:

- An identifier must begin with a letter or underscore.
- The remaining characters may contain letters, digits, or underscores.
- Identifiers are case-sensitive.
- Reserved keywords cannot be used as identifiers.

Examples:

Valid identifiers:

```text
age
student_name
total123
calculate_sum
_private
```

Invalid identifiers:

```text
123student
my-name
```

## 5. Integer Literals

Integer literals represent whole numbers without a decimal point.

Examples:

```text
0
10
250
-15
```

The minus sign is recognized separately as a unary or subtraction operator. The number itself is an integer literal.

Token type: `INTEGER`.

## 6. Floating-Point Literals

Floating-point literals represent numbers containing a decimal point.

Examples:

```text
3.14
10.5
0.75
```

Token type: `FLOAT_LITERAL`.

The initial Luma version requires at least one digit before and after the decimal point.

## 7. String Literals

String literals represent text enclosed in double quotation marks.

Examples:

```text
"Hello"
"Welcome to Luma"
"Compiler Design"
```

Token type: `STRING_LITERAL`.

For the initial version, strings cannot contain an unescaped double quotation mark or a newline. Escape sequences are not supported yet.

## 8. Boolean Literals

Boolean literals represent logical truth values.

| Literal | Token Type |
|---|---|
| `true` | TRUE |
| `false` | FALSE |

Examples:

```text
bool is_valid = true;
bool is_finished = false;
```

## 9. Operators

Operators perform calculations, comparisons, assignments, and logical operations.

### 9.1 Arithmetic Operators

| Operator | Token Type | Purpose |
|---|---|---|
| `+` | PLUS | Addition |
| `-` | MINUS | Subtraction or unary negation |
| `*` | MULTIPLY | Multiplication |
| `/` | DIVIDE | Division |
| `%` | MODULO | Remainder |

### 9.2 Assignment Operator

| Operator | Token Type | Purpose |
|---|---|---|
| `=` | ASSIGN | Assigns a value |

### 9.3 Comparison Operators

| Operator | Token Type | Purpose |
|---|---|---|
| `==` | EQUAL | Equal to |
| `!=` | NOT_EQUAL | Not equal to |
| `<` | LESS | Less than |
| `>` | GREATER | Greater than |
| `<=` | LESS_EQUAL | Less than or equal to |
| `>=` | GREATER_EQUAL | Greater than or equal to |

### 9.4 Logical Operators

| Operator | Token Type | Purpose |
|---|---|---|
| `&&` | AND | Logical AND |
| `||` | OR | Logical OR |
| `!` | NOT | Logical NOT |

### 9.5 Function Arrow

| Symbol | Token Type | Purpose |
|---|---|---|
| `->` | ARROW | Separates function parameters from the return type |

Example:

```text
fn add(a: int, b: int) -> int {
    return a + b;
}
```

## 10. Punctuation Symbols

Punctuation symbols organize Luma programs.

| Symbol | Token Type | Purpose |
|---|---|---|
| `(` | LPAREN | Opening parenthesis |
| `)` | RPAREN | Closing parenthesis |
| `{` | LBRACE | Opening block |
| `}` | RBRACE | Closing block |
| `,` | COMMA | Separates parameters or arguments |
| `:` | COLON | Separates parameter names from types |
| `;` | SEMICOLON | Terminates statements |

## 11. Comments

Luma supports single-line comments beginning with `//`.

Example:

```text
// This is a comment
int age = 20;
```

The lexer ignores comments and does not generate tokens for their contents.

## 12. Whitespace

Whitespace includes:

- Spaces
- Tabs
- Newline characters

The lexer ignores whitespace between tokens.

Whitespace is useful for separating source-code elements and tracking line numbers.

## 13. Token Position Information

Each token should store:

- Token type
- Token value
- Line number
- Column number

This information helps the compiler report errors at the correct source-code location.

Example:

```text
int age = 20;
```

The token `age` has a token type of `IDENTIFIER` and a value of `age`.

## 14. End-of-File Token

At the end of the source code, the lexer generates an `EOF` token.

Token type: `EOF`.

This informs the parser that there are no more tokens to process.

## 15. Lexical Errors

The lexer must detect invalid source-code characters and malformed tokens.

Examples of lexical errors include:

1. An unexpected character that is not part of the Luma language.
2. An unterminated string literal.
3. A malformed floating-point literal.

Error messages should include the line and column where the error occurred whenever possible.

## 16. Longest-Match Rule

When multiple operators begin with the same character, the lexer should recognize the longest valid operator first.

Examples:

- `==` must be recognized as `EQUAL`, not two assignment operators.
- `>=` must be recognized as `GREATER_EQUAL`, not two separate tokens.
- `->` must be recognized as `ARROW`.
- `&&` must be recognized as `AND`.

This rule prevents operators from being incorrectly divided into smaller tokens.

## 17. Token Naming Summary

The following token names will be used when implementing the lexer:

- Keywords: `FN`, `INT`, `FLOAT`, `BOOL`, `STRING`, `VOID`, `IF`, `ELSE`, `WHILE`, `RETURN`, `PRINT`, `TRUE`, `FALSE`.
- Names and literals: `IDENTIFIER`, `INTEGER`, `FLOAT_LITERAL`, `STRING_LITERAL`.
- Operators: `PLUS`, `MINUS`, `MULTIPLY`, `DIVIDE`, `MODULO`, `ASSIGN`, `EQUAL`, `NOT_EQUAL`, `LESS`, `GREATER`, `LESS_EQUAL`, `GREATER_EQUAL`, `AND`, `OR`, `NOT`, `ARROW`.
- Punctuation: `LPAREN`, `RPAREN`, `LBRACE`, `RBRACE`, `COMMA`, `COLON`, `SEMICOLON`.
- Special token: `EOF`.

## 18. Conclusion

This specification defines the tokens that the Luma lexer must recognize.

It provides the foundation for implementing `lexer.py`, which will convert Luma source code into a token stream for the parser.