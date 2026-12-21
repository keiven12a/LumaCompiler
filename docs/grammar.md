# Luma Programming Language — Formal Grammar (EBNF)

## 1. Introduction

This document defines the formal grammar of the Luma programming language using Extended Backus–Naur Form (EBNF).

The grammar describes how valid Luma programs, declarations, statements, expressions, and functions must be structured.

It will serve as the foundation for implementing the Luma parser.

## 2. Program Structure

A Luma program consists of zero or more top-level items. A top-level item can be a function declaration or a statement.

```ebnf
program = { top_level_item } ;

top_level_item = function_declaration
               | statement ;
```

## 3. Data Types

Luma supports four basic data types and one function return type.

```ebnf
type = "int"
     | "float"
     | "bool"
     | "string" ;

return_type = type | "void" ;
```

## 4. Variable Declarations

Variables must be declared using an explicit data type.

```ebnf
variable_declaration =
    type, identifier, "=", expression, ";" ;
```

Examples:

```text
int age = 20;
float price = 25.5;
bool active = true;
string name = "Alex";
```

## 5. Assignments

An existing variable can receive a new value.

```ebnf
assignment =
    identifier, "=", expression, ";" ;
```

Example:

```text
int age = 20;
age = 25;
```

## 6. Statements

Statements define the operations that Luma programs can perform.

```ebnf
statement = variable_declaration
          | assignment
          | print_statement
          | if_statement
          | while_statement
          | return_statement
          | function_call_statement
          | block ;
```

## 7. Blocks

A block contains zero or more statements enclosed in curly braces.

```ebnf
block = "{", { statement }, "}" ;
```

Example:

```text
{
    int number = 10;
    print(number);
}
```

## 8. Print Statement

The built-in `print()` function displays one expression.

```ebnf
print_statement =
    "print", "(", expression, ")", ";" ;
```

Examples:

```text
print("Hello, Luma!");
print(100);
print(true);
```

## 9. Conditional Statements

### 9.1 If Statement

```ebnf
if_statement =
    "if", "(", expression, ")", block,
    [ "else", block ] ;
```

Example:

```text
if (age >= 18) {
    print("Adult");
}
```

### 9.2 If-Else Statement

```text
if (age >= 18) {
    print("Adult");
} else {
    print("Minor");
}
```

## 10. While Loop

A while loop executes its block repeatedly while its condition is true.

```ebnf
while_statement =
    "while", "(", expression, ")", block ;
```

Example:

```text
int count = 1;

while (count <= 5) {
    print(count);
    count = count + 1;
}
```

## 11. Function Declarations

Functions are declared using the `fn` keyword.

```ebnf
function_declaration =
    "fn", identifier, "(",
    [ parameter_list ],
    ")", "->", return_type, block ;
```

### 11.1 Function Parameters

```ebnf
parameter_list =
    parameter, { ",", parameter } ;

parameter =
    identifier, ":", type ;
```

Example:

```text
fn add(a: int, b: int) -> int {
    return a + b;
}
```

### 11.2 Return Statements

```ebnf
return_statement =
    "return", expression, ";" ;
```

Example:

```text
fn calculate() -> int {
    return 100;
}
```

A return statement with a value is allowed only inside a non-void function. The semantic analyzer will verify that the returned value matches the declared return type.

Void functions do not require a return statement.

## 12. Function Calls

A function call consists of a function name followed by parentheses and optional arguments.

```ebnf
function_call =
    identifier, "(", [ argument_list ], ")" ;

function_call_statement =
    function_call, ";" ;
```

### 12.1 Function Arguments

```ebnf
argument_list =
    expression, { ",", expression } ;
```

Examples:

```text
add(10, 20);

int result = add(10, 20);
```

The semantic analyzer will check the number and types of arguments.

## 13. Expressions

Expressions represent values and operations.

The grammar defines operator precedence from lowest to highest.

### 13.1 Logical OR

```ebnf
expression = logical_or ;

logical_or =
    logical_and, { "||", logical_and } ;
```

### 13.2 Logical AND

```ebnf
logical_and =
    equality, { "&&", equality } ;
```

### 13.3 Equality Operators

```ebnf
equality =
    comparison, { ("==" | "!="), comparison } ;
```

### 13.4 Comparison Operators

```ebnf
comparison =
    additive, { ("<" | ">" | "<=" | ">="), additive } ;
```

### 13.5 Addition and Subtraction

```ebnf
additive =
    multiplicative, { ("+" | "-"), multiplicative } ;
```

### 13.6 Multiplication, Division, and Modulus

```ebnf
multiplicative =
    unary, { ("*" | "/" | "%"), unary } ;
```

### 13.7 Unary Operators

```ebnf
unary =
    ("!" | "-"), unary
    | primary ;
```

### 13.8 Primary Expressions

```ebnf
primary =
    integer_literal
    | float_literal
    | string_literal
    | boolean_literal
    | function_call
    | identifier
    | "(", expression, ")" ;
```

Examples:

```text
10 + 20
a * b
age >= 18
true && false
!(age < 18)
add(10, 20)
```

## 14. Literals

Literals are constant values written directly in source code.

```ebnf
integer_literal = digit, { digit } ;

float_literal =
    digit, { digit }, ".", digit, { digit } ;

boolean_literal = "true" | "false" ;

string_literal =
    '"', { string_character }, '"' ;
```
string_character = ? any character except double quotation mark and newline ? ;

## 15. Identifiers

Identifiers are names used for variables and functions.

```ebnf
identifier =
    ( letter | "_" ),
    { letter | digit | "_" } ;
```

Examples:

```text
age
studentName
_total
number1
```

Identifiers cannot begin with a digit and cannot be reserved keywords.

## 16. Basic Lexical Rules

The following rules describe the basic characters recognized by the lexer.

```ebnf
digit = "0" | "1" | "2" | "3" | "4"
      | "5" | "6" | "7" | "8" | "9" ;

uppercase_letter =
    "A" | "B" | "C" | "D" | "E" | "F" | "G"
  | "H" | "I" | "J" | "K" | "L" | "M" | "N"
  | "O" | "P" | "Q" | "R" | "S" | "T" | "U"
  | "V" | "W" | "X" | "Y" | "Z" ;

lowercase_letter =
    "a" | "b" | "c" | "d" | "e" | "f" | "g"
  | "h" | "i" | "j" | "k" | "l" | "m" | "n"
  | "o" | "p" | "q" | "r" | "s" | "t" | "u"
  | "v" | "w" | "x" | "y" | "z" ;

letter = uppercase_letter | lowercase_letter ;

Comments begin with `//` and continue to the end of the line. The lexer ignores comments and whitespace outside string literals.

## 17. Reserved Keywords

The following words are reserved and cannot be used as identifiers:

| Keyword | Purpose |
|---|---|
| `int` | Integer type |
| `float` | Floating-point type |
| `bool` | Boolean type |
| `string` | String type |
| `void` | Function return type |
| `true` | Boolean true value |
| `false` | Boolean false value |
| `fn` | Function declaration |
| `if` | Conditional statement |
| `else` | Alternative conditional branch |
| `while` | Loop statement |
| `return` | Function return |

The built-in name `print` is reserved for output statements.

## 18. Operators and Symbols

### Arithmetic Operators

```text
+  -  *  /  %
```

### Comparison Operators

```text
==  !=  <  >  <=  >=
```

### Logical Operators

```text
&&  ||  !
```

### Other Symbols

```text
=  :  ->  ;  ,  (  )  {  }
```

## 19. Operator Precedence

Operators are evaluated according to the following precedence, from highest to lowest.

| Priority | Operators | Description |
|---|---|---|
| 1 | `!`, unary `-` | Unary operations |
| 2 | `*`, `/`, `%` | Multiplication and division |
| 3 | `+`, `-` | Addition and subtraction |
| 4 | `<`, `>`, `<=`, `>=` | Comparisons |
| 5 | `==`, `!=` | Equality |
| 6 | `&&` | Logical AND |
| 7 | `||` | Logical OR |

Operators at the same binary precedence level are evaluated from left to right.

Parentheses can be used to change the evaluation order.

## 20. Complete Example Program

The following example demonstrates several grammar rules together.

```text
// Luma example program

fn add(a: int, b: int) -> int {
    return a + b;
}

int age = 20;
int result = add(10, 20);

if (age >= 18) {
    print("Adult");
} else {
    print("Minor");
}

while (result > 0) {
    result = result - 1;
}
```

## 21. Grammar Summary

The Luma grammar defines the structure of valid programs, including:

- Variable declarations and assignments.
- Data types and function declarations.
- Arithmetic, comparison, and logical expressions.
- Conditional statements using `if` and `else`.
- Repetition using `while`.
- Function calls and return statements.
- Output using the built-in `print()` statement.

## 22. Conclusion

This grammar provides the formal foundation for the Luma programming language. It will guide the development of the parser, which checks whether source code follows the language's syntax rules.