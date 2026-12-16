# Luma Programming Language and Compiler

A custom, statically typed programming language and compiler built from scratch using Python 3.

## 1. Project Overview

**Luma** is a simple, statically typed programming language designed as a university compiler design project. The compiler will be implemented in Python 3 and will translate Luma source code into executable Python 3 code.

The main goal is to understand the fundamental stages of compiler construction, including lexical analysis, syntax analysis, semantic analysis, and code generation.

### Project Goals

- Design a simple programming language with clear syntax.
- Implement a lexical analyzer (lexer).
- Implement a syntax analyzer (parser).
- Build an Abstract Syntax Tree (AST).
- Implement static type checking and semantic analysis.
- Generate equivalent Python 3 code.
- Build a command-line interface (CLI).
- Test the compiler using different Luma programs.

## 2. Language Features

Luma will support the following features:

| Feature | Description |
|---|---|
| Integers | `int` |
| Floating-point numbers | `float` |
| Boolean values | `bool` |
| Strings | `string` |
| Variables | Declaration and assignment |
| Arithmetic operators | `+`, `-`, `*`, `/`, `%` |
| Comparison operators | `==`, `!=`, `<`, `>`, `<=`, `>=` |
| Logical operators | `&&`, `||`, `!` |
| Conditional statements | `if`, `else` |
| Loops | `while` |
| Functions | Typed parameters and return values |
| Return statements | Return values from functions |
| Built-in functions | `print()` |
| Static type checking | Detect incompatible types before execution |
| Scope management | Global and local variable scopes |

### Example Luma Program

```text
// My first Luma program

fn add(a: int, b: int) -> int {
    return a + b;
}

int result = add(10, 20);

print(result);
```

Expected output:

```text
30
```

## 3. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.13 | Compiler implementation |
| Visual Studio Code | Development environment |
| Git | Version control |
| GitHub | Project repository |
| pytest | Automated testing |
| PowerShell | Terminal and command execution |

The initial implementation will use Python's standard library. Additional packages will only be introduced when necessary.

---

# 4. Complete 21-Day Development Roadmap

The project will be developed in four major phases.

## PHASE 1: Language Design and Lexical Analysis

**Days 1–7**

### Day 1: Language Design and Requirements

**Objectives:**
- Understand the purpose of Luma.
- Define the language features.
- Decide the supported data types.
- Define variable declaration and assignment rules.
- Define operators and control-flow statements.
- Decide how functions will work.

**Tasks:**
- Write the language design document.
- Define naming rules for variables and functions.
- Define comment syntax.
- Define basic program structure.

**Deliverables:**
- `docs/design.md`
- Initial language requirements.

### Day 2: Define the Language Grammar

**Objectives:**
- Understand formal grammar.
- Learn EBNF notation.
- Define the syntax of Luma.

**Tasks:**
- Define grammar for variable declarations.
- Define grammar for assignments.
- Define grammar for expressions.
- Define grammar for `if/else`.
- Define grammar for `while`.
- Define grammar for functions and return statements.

**Deliverables:**
- `docs/grammar.md`
- Complete initial EBNF grammar.

### Day 3: Understand Lexical Analysis

**Objectives:**
- Understand how source code becomes tokens.
- Learn token types and patterns.

**Tasks:**
- Study identifiers and keywords.
- Study integer and float literals.
- Study string and boolean literals.
- Identify arithmetic and logical operators.
- Identify punctuation and separators.
- Design the token structure.

**Deliverables:**
- Token specification.
- Lexer design.

### Day 4: Implement the Lexer — Part 1

**Objectives:**
- Build the first version of the lexical analyzer.

**Tasks:**
- Create token definitions.
- Implement keyword recognition.
- Implement identifiers.
- Implement integer literals.
- Implement floating-point literals.
- Implement boolean literals.

**Deliverables:**
- Initial implementation of `lexer.py`.

### Day 5: Implement the Lexer — Part 2

**Objectives:**
- Complete lexical analysis.

**Tasks:**
- Recognize string literals.
- Recognize arithmetic operators.
- Recognize comparison operators.
- Recognize logical operators.
- Recognize punctuation.
- Handle whitespace and comments.
- Detect invalid characters.

**Deliverables:**
- Complete initial lexer.

### Day 6: Lexer Testing

**Objectives:**
- Verify that the lexer produces correct tokens.

**Tasks:**
- Test keywords.
- Test identifiers.
- Test integer and float values.
- Test strings.
- Test operators.
- Test comments.
- Test invalid characters.

**Deliverables:**
- `tests/test_lexer.py`
- Passing lexer tests.

### Day 7: Review and Improve the Lexer

**Objectives:**
- Review the lexer implementation.
- Fix errors and improve reliability.

**Tasks:**
- Test multiple statements.
- Test operators with different combinations.
- Check token positions and line numbers.
- Improve lexical error messages.
- Review the lexer against the grammar.

**Deliverables:**
- Stable lexer implementation.
- Completed Phase 1.

---

## PHASE 2: Syntax Analysis and Abstract Syntax Tree

**Days 8–14**

### Day 8: Design the Abstract Syntax Tree

**Objectives:**
- Understand AST structure.
- Learn how syntax is represented as nodes.

**Tasks:**
- Design program nodes.
- Design variable declaration nodes.
- Design assignment nodes.
- Design binary and unary expression nodes.
- Design conditional and loop nodes.
- Design function and return nodes.

**Deliverables:**
- AST architecture.
- Initial `ast_nodes.py`.

### Day 9: Implement AST Classes

**Objectives:**
- Create the AST node classes.

**Tasks:**
- Implement program node.
- Implement variable declaration node.
- Implement assignment node.
- Implement literal nodes.
- Implement identifier node.
- Implement binary and unary expression nodes.

**Deliverables:**
- Initial AST implementation.

### Day 10: Implement Parser — Part 1

**Objectives:**
- Build the syntax analyzer.

**Tasks:**
- Understand recursive descent parsing.
- Implement token navigation.
- Implement token matching.
- Parse variable declarations.
- Parse assignments.
- Parse basic statements.

**Deliverables:**
- Initial `parser.py`.

### Day 11: Implement Parser — Part 2

**Objectives:**
- Parse arithmetic and logical expressions.

**Tasks:**
- Parse integer and float expressions.
- Parse string and boolean expressions.
- Implement operator precedence.
- Implement operator associativity.
- Parse comparison expressions.
- Parse logical expressions.
- Support parentheses.

**Deliverables:**
- Expression parser.

### Day 12: Implement Control Flow Parsing

**Objectives:**
- Parse conditional and loop statements.

**Tasks:**
- Parse `if` statements.
- Parse `else` statements.
- Parse `while` loops.
- Parse nested blocks.
- Handle missing braces and semicolons.

**Deliverables:**
- Control-flow parser.

### Day 13: Implement Function Parsing

**Objectives:**
- Support function definitions and calls.

**Tasks:**
- Parse function declarations.
- Parse typed parameters.
- Parse return types.
- Parse function calls.
- Parse return statements.
- Support nested expressions in function calls.

**Deliverables:**
- Function parser.
- Updated AST nodes.

### Day 14: Parser Testing and Review

**Objectives:**
- Verify syntax analysis.

**Tasks:**
- Test variable declarations.
- Test expressions.
- Test operator precedence.
- Test conditionals and loops.
- Test function definitions and calls.
- Test invalid syntax.
- Improve syntax error messages.

**Deliverables:**
- `tests/test_parser.py`
- Stable parser.
- Completed Phase 2.

---

## PHASE 3: Semantic Analysis and Static Type Checking

**Days 15–17**

### Day 15: Implement Symbol Table and Scope Management

**Objectives:**
- Understand symbol tables.
- Manage variable and function information.

**Tasks:**
- Design the symbol table.
- Store variable names and types.
- Store function signatures.
- Implement global scope.
- Implement local scope.
- Handle nested scopes.
- Detect duplicate declarations.

**Deliverables:**
- Symbol table implementation.
- Initial `semantic.py`.

### Day 16: Implement Static Type Checking

**Objectives:**
- Detect type errors before code execution.

**Tasks:**
- Check variable declaration types.
- Check assignment compatibility.
- Check arithmetic operand types.
- Check comparison expressions.
- Check logical expressions.
- Check function argument types.
- Check function return types.

**Deliverables:**
- Static type checker.
- Semantic error handling.

### Day 17: Complete Semantic Analysis and Testing

**Objectives:**
- Complete semantic validation.

**Tasks:**
- Detect undefined variables.
- Detect duplicate declarations.
- Detect undefined functions.
- Validate function calls.
- Detect invalid return statements.
- Check condition types.
- Test invalid programs.

**Deliverables:**
- Complete initial semantic analyzer.
- `tests/test_semantic.py`
- Completed Phase 3.

---

## PHASE 4: Code Generation, Integration, and Final Testing

**Days 18–21**

### Day 18: Implement Python Code Generation — Part 1

**Objectives:**
- Translate Luma AST nodes into Python code.

**Tasks:**
- Design the code generator.
- Generate variable declarations.
- Generate assignments.
- Generate arithmetic expressions.
- Generate comparison expressions.
- Generate logical expressions.
- Generate print statements.

**Deliverables:**
- Initial `codegen.py`.

### Day 19: Implement Code Generation — Part 2

**Objectives:**
- Support complete Luma programs.

**Tasks:**
- Generate `if/else` statements.
- Generate `while` loops.
- Generate function definitions.
- Generate function calls.
- Generate return statements.
- Handle indentation.
- Handle variable scopes consistently.

**Deliverables:**
- Complete initial Python code generator.

### Day 20: Integrate All Compiler Stages

**Objectives:**
- Connect the complete compiler pipeline.

**Tasks:**
- Connect the lexer to the parser.
- Connect the parser to the AST.
- Connect the AST to semantic analysis.
- Connect semantic analysis to code generation.
- Implement the command-line interface.
- Support input Luma files.
- Support output Python files.
- Handle compilation errors.

**Expected command:**

```powershell
python main.py examples/hello.luma -o output/hello.py
```

**Deliverables:**
- Working compiler pipeline.
- `main.py`
- Generated Python output.

### Day 21: Final Testing, Documentation, and Submission

**Objectives:**
- Verify the complete compiler.
- Prepare the project for university submission.

**Tasks:**
- Run all automated tests.
- Test simple Luma programs.
- Test arithmetic operations.
- Test functions.
- Test loops and conditionals.
- Test invalid programs.
- Fix remaining errors.
- Update the README.
- Prepare project documentation.
- Prepare a demonstration program.
- Review the final GitHub repository.

**Deliverables:**
- Working Luma compiler.
- Complete documentation.
- Automated test suite.
- Example programs.
- Final university project demonstration.

---

# 5. Compiler Architecture

The Luma compiler will follow this pipeline:

```text
       Luma Source Code
               |
               v
       Lexical Analysis
             Lexer
               |
               v
            Tokens
               |
               v
       Syntax Analysis
             Parser
               |
               v
      Abstract Syntax Tree
              AST
               |
               v
       Semantic Analysis
        Type Checking
        Symbol Table
               |
               v
        Code Generation
          Python 3
               |
               v
        Generated .py File
               |
               v
         Python Execution
```

### Explanation of Compiler Stages

1. **Lexical Analysis:** Converts source code into tokens.
2. **Syntax Analysis:** Checks grammar and constructs the AST.
3. **Semantic Analysis:** Checks variable declarations, scopes, function usage, and data types.
4. **Code Generation:** Converts the validated AST into Python 3 source code.
5. **Execution:** The generated Python file can be executed using Python 3.

---

# 6. Project Directory Structure

The project will use the following structure:

```text
LumaCompiler/
│
├── lexer.py
├── ast_nodes.py
├── parser.py
├── semantic.py
├── codegen.py
├── main.py
│
├── tests/
│   ├── test_lexer.py
│   ├── test_parser.py
│   ├── test_semantic.py
│   └── test_codegen.py
│
├── examples/
│   ├── hello.luma
│   ├── fibonacci.luma
│   ├── functions.luma
│   └── loops.luma
│
├── docs/
│   ├── design.md
│   └── grammar.md
│
├── output/
│
├── README.md
└── .gitignore
```

### File Responsibilities

| File | Responsibility |
|---|---|
| `lexer.py` | Converts source code into tokens |
| `ast_nodes.py` | Defines AST node classes |
| `parser.py` | Checks syntax and builds the AST |
| `semantic.py` | Performs type checking and semantic validation |
| `codegen.py` | Generates Python 3 code |
| `main.py` | Runs the compiler pipeline |
| `tests/` | Contains automated tests |
| `examples/` | Contains Luma example programs |
| `docs/` | Contains language design and grammar documentation |
| `output/` | Stores generated Python files |

---

# 7. Testing Strategy

Testing will be performed throughout development.

### Lexer Testing
- Correct keyword recognition.
- Correct identifier recognition.
- Correct number and string recognition.
- Correct operator recognition.
- Detection of invalid characters.

### Parser Testing
- Correct variable declaration parsing.
- Correct expression parsing.
- Correct operator precedence.
- Correct function parsing.
- Correct control-flow parsing.
- Detection of invalid syntax.

### Semantic Testing
- Detection of undefined variables.
- Detection of duplicate declarations.
- Detection of incompatible types.
- Validation of function arguments.
- Validation of return types.
- Validation of variable scopes.

### Code Generator Testing
- Correct Python code generation.
- Correct indentation.
- Correct variable and function generation.
- Correct control-flow generation.
- Successful execution of generated Python files.

### End-to-End Testing

The final compiler should successfully compile and execute programs such as:

- Hello World.
- Arithmetic calculator.
- Conditional statements.
- While loops.
- Functions.
- Fibonacci sequence.

---

# 8. Final Project Acceptance Criteria

The project will be considered complete when the following requirements are satisfied.

- [ ] Luma language syntax is documented.
- [ ] EBNF grammar is defined.
- [ ] Lexer recognizes all supported tokens.
- [ ] Parser constructs a valid AST.
- [ ] AST represents supported language constructs.
- [ ] Symbol table manages variables and functions.
- [ ] Static type checking works.
- [ ] Semantic errors are reported clearly.
- [ ] Python code generation works.
- [ ] Functions and control-flow statements work.
- [ ] Command-line compilation works.
- [ ] Generated Python programs execute correctly.
- [ ] Automated tests pass.
- [ ] Example programs are included.
- [ ] README and technical documentation are complete.
- [ ] Project is ready for demonstration and submission.

---

# 9. Development Rules

To maintain code quality and make the project easier to understand:

1. Implement one compiler stage at a time.
2. Understand the purpose of every file before coding.
3. Write tests after implementing each major feature.
4. Fix errors before moving to the next stage.
5. Use meaningful variable and function names.
6. Keep the lexer, parser, semantic analyzer, and code generator separate.
7. Use Git to track development progress.
8. Document important design decisions.
9. Avoid adding unnecessary features before completing the required language.
10. Test the complete compiler regularly.

---

# 10. Final Project Goal

At the end of the 21-day development period, Luma will be a functional educational programming language and compiler.

A user will be able to write a program using Luma syntax, compile it through the implemented compiler, generate Python 3 code, and execute the generated program.

**Project Name:** Luma Programming Language and Compiler  
**Implementation Language:** Python 3  
**Target Language:** Python 3  
**Development Duration:** 21 Days  
**Project Type:** University Compiler Design Assignment

**Build it step by step. Understand every stage. Test every feature. Complete Luma!**