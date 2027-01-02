
import argparse
from pathlib import Path

from lexer import Lexer, LexerError
from parser import Parser, ParserError
from semantic import SemanticAnalyzer, SemanticError
from codegen import CodeGenerator


def compile_file(source_path, output_path):
    """Compile a Luma source file into Python code."""

    # Step 1: Read the Luma source file
    source = Path(source_path).read_text(encoding="utf-8")

    # Step 2: Lexical analysis
    lexer = Lexer(source)
    tokens = lexer.tokenize()

    # Step 3: Syntax analysis
    parser = Parser(tokens)
    program = parser.parse_program()

    # Step 4: Semantic analysis
    analyzer = SemanticAnalyzer()
    analyzer.analyze(program)

    # Step 5: Generate Python code
    generator = CodeGenerator()
    python_code = generator.generate(program)

    # Step 6: Create output directory if necessary
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Step 7: Save generated Python code
    output_file.write_text(python_code, encoding="utf-8")

    print("Compilation successful!")
    print(f"Source: {source_path}")
    print(f"Output: {output_file}")


def main():
    """Handle command-line arguments."""

    argument_parser = argparse.ArgumentParser(
        description="Luma Compiler - Compile Luma programs into Python."
    )

    argument_parser.add_argument(
        "source",
        help="Path to the Luma source file."
    )

    argument_parser.add_argument(
        "-o",
        "--output",
        help="Path for the generated Python file."
    )

    args = argument_parser.parse_args()

    # Use the source filename with a .py extension by default
    output_path = args.output

    if output_path is None:
        output_path = str(Path(args.source).with_suffix(".py"))

    try:
        compile_file(args.source, output_path)

    except (LexerError, ParserError, SemanticError) as error:
        print(f"Compilation error: {error}")
        raise SystemExit(1)

    except OSError as error:
        print(f"File error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
