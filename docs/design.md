# Luma Programming Language — Design Specification

## 1. Introduction

Luma is a simple, statically typed programming language developed as a university Compiler Design project. The language is designed to demonstrate the fundamental concepts of compiler construction.

The compiler will be implemented using Python 3 and will translate Luma source code into executable Python 3 code.

Luma is intended to be easy to learn, understand, and implement while supporting essential programming language features.

## 2. Language Objectives

The main objectives of Luma are:

- Provide simple and readable programming syntax.
- Support basic data types and variables.
- Support arithmetic, comparison, and logical operations.
- Provide conditional statements and loops.
- Support user-defined functions.
- Perform static type checking.
- Detect syntax and semantic errors.
- Generate equivalent Python 3 code.

## 3. Language Characteristics

| Characteristic | Description |
|---|---|
| Language name | Luma |
| Language type | Statically typed |
| Implementation language | Python 3 |
| Target language | Python 3 |
| Programming style | Procedural |
| Variable declaration | Explicit type declaration |
| Statement terminator | Semicolon (`;`) |
| Block delimiters | Curly braces (`{ }`) |
| Single-line comments | `//` |

## 4. Supported Data Types

Luma will support the following data types:

### 4.1 Integer (`int`)

Used to represent whole numbers.

Example:

```text
int age = 20;
int count = 100;
```

### 4.2 Floating-Point (`float`)

Used to represent decimal numbers.

Example:

```text
float price = 25.5;
float average = 85.75;
```

### 4.3 Boolean (`bool`)

Used to represent logical values.

Possible values are `true` and `false`.

Example:

```text
bool isStudent = true;
bool passed = false;
```

### 4.4 String (`string`)

Used to represent text enclosed in double quotation marks.

Example:

```text
string name = "Alex";
string message = "Welcome to Luma";
```

### 4.5 Void (`void`)

Used as the return type of functions that do not return a value.

Example:

```text
fn greet() -> void {
    print("Hello!");
}
```

## 5. Variables and Assignments

Variables must be declared using an explicit data type before they are used.

Declaration syntax:

```text
data_type variable_name = value;
```

Examples:

```text
int age = 20;
float grade = 90.5;
bool active = true;
string username = "Alex";
```

Variables can be assigned new values after declaration.

Example:

```text
int age = 20;
age = 21;
```

The assigned value must be compatible with the variable's declared type.

Luma will not support implicit type conversion in its initial version.

## 6. Operators

### 6.1 Arithmetic Operators

| Operator | Meaning |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `%` | Modulus |

Example:

```text
int a = 10;
int b = 5;

int sum = a + b;
int difference = a - b;
int product = a * b;
float result = a / b;
int remainder = a % b;
```

Division (`/`) produces a floating-point result.

### 6.2 Comparison Operators

| Operator | Meaning |
|---|---|
| `==` | Equal to |
| `!=` | Not equal to |
| `<` | Less than |
| `>` | Greater than |
| `<=` | Less than or equal to |
| `>=` | Greater than or equal to |

Comparison expressions produce a boolean result.

### 6.3 Logical Operators

| Operator | Meaning |
|---|---|
| `&&` | Logical AND |
| `||` | Logical OR |
| `!` | Logical NOT |

Example:

```text
bool result = true && false;
bool another = true || false;
bool opposite = !true;
```

## 7. Control Flow Statements

### 7.1 If Statement

The `if` statement executes a block when its condition is true.

Example:

```text
int age = 20;

if (age >= 18) {
    print("Adult");
}
```

### 7.2 If-Else Statement

The `else` block executes when the `if` condition is false.

Example:

```text
int age = 16;

if (age >= 18) {
    print("Adult");
} else {
    print("Minor");
}
```

Conditions must evaluate to a boolean value.

### 7.3 While Loop

The `while` loop repeatedly executes a block while its condition is true.

Example:

```text
int count = 1;

while (count <= 5) {
    print(count);
    count = count + 1;
}
```

## 8. Functions

Functions allow programmers to organize code into reusable blocks.

Luma functions will support:

- Function names.
- Typed parameters.
- Return types.
- Return statements.
- Function calls.

Function declaration syntax:

```text
fn function_name(parameter: type) -> return_type {
    // Function body
}
```

Example:

```text
fn add(a: int, b: int) -> int {
    return a + b;
}

int result = add(10, 20);
print(result);
```

Functions without a return value will use the `void` return type.

Functions will be declared at the top level in the initial version of Luma.

Function return rules:
- Non-void functions must return a value of the declared type.
- Void functions must not return a value.
- Return statements are only allowed inside functions.

## 9. Built-in Functions

Luma will initially provide one built-in function:

### print()

The `print()` function displays a value on the screen.

Example:

```text
print("Hello, Luma!");
print(100);
print(true);
```

The initial version will support one argument per `print()` call.

## 10. Comments

Luma supports single-line comments beginning with `//`.

Example:

```text
// This is a Luma comment

int age = 20; // Store the user's age
```

Comments are ignored during lexical analysis.

## 11. Naming Rules

Identifiers are names used for variables and functions.

The following rules apply:

- An identifier must begin with a letter or underscore.
- It may contain letters, digits, and underscores.
- It cannot begin with a digit.
- Keywords cannot be used as identifiers.
- Identifiers are case-sensitive.

Valid identifiers:

```text
age
studentName
_total
number1
```

Invalid identifiers:

```text
1number
student-name
int
```

## 12. Scope Management

Luma will support global and local variable scopes.

- Variables declared outside functions belong to the global scope.
- Variables declared inside functions belong to the function's local scope.
- Variables declared inside nested blocks belong to their block scope.
- A variable must be declared before it is used.
- Duplicate declarations in the same scope are not allowed.

- An inner block may declare a variable with the same name as
  a variable in an outer scope. The inner declaration hides
  the outer declaration within that block.

The compiler will use a symbol table to manage declared variables and functions.

## 13. Type Checking Rules

Luma is statically typed, meaning the compiler checks data types before generating target code.

Examples of valid operations:

```text
int a = 10;
int b = 20;
int sum = a + b;
```

Examples of invalid operations:

```text
int age = "twenty";
```

```text
bool result = 10 + 20;
```

```text
int number = 10;
string name = "Alex";
int answer = number + name;
```

The compiler must report incompatible types as semantic errors.

Initial type rules:

- Arithmetic operations require compatible numeric operands.
- Modulus (`%`) requires integer operands.
- Division (`/`) produces a float.
- Comparison operations produce boolean values.
- Logical operations require boolean operands.
- Conditions in `if` and `while` must be boolean.
- Assignments must match the declared variable type.
- Function arguments must match parameter types.
- Return values must match the declared function return type.
- Implicit type conversion is not supported.

Arithmetic result rules:
- int + int produces int.
- int - int produces int.
- int * int produces int.
- If either operand is float, the result is float.
- Division (/) always produces float.


## 14. Error Handling

The compiler will identify and report three main categories of errors.

### 14.1 Lexical Errors

Errors caused by invalid characters or malformed tokens.

Example:

```text
int age = @20;
```

### 14.2 Syntax Errors

Errors caused by incorrect language grammar.

Example:

```text
int age = 20
```

The semicolon is missing.

### 14.3 Semantic Errors

Errors caused by incorrect program meaning or type usage.

Example:

```text
int age = "Alex";
```

The assigned value has an incompatible type.

Error messages should identify the error category and, where possible, the source line.

## 15. Compiler Architecture

The Luma compiler will contain the following stages:

1. Lexical Analysis — converts source code into tokens.
2. Syntax Analysis — checks grammar and builds the Abstract Syntax Tree.
3. Semantic Analysis — checks types, declarations, and scopes.
4. Code Generation — converts the validated AST into Python 3 code.
5. Execution — runs the generated Python program using Python 3.

## 16. Initial Language Limitations

To keep the project manageable within the development period, the initial version will not support:

- Classes and objects.
- Inheritance.
- Arrays and lists.
- Pointers.
- File handling.
- Modules and packages.
- Exception handling.
- User-defined data structures.
- Advanced memory management.

These features may be considered for future versions.

## 17. Conclusion

Luma is designed as a small but functional statically typed programming language. Its features are intentionally limited to essential programming concepts so that the compiler can be implemented, tested, and demonstrated within the university project schedule.

The design provides the foundation for implementing the lexer, parser, Abstract Syntax Tree, semantic analyzer, and Python code generator.
