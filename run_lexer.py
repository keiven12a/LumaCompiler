
from pathlib import Path
from lexer import Lexer

# Read the Luma source file
source = Path("examples/lexer_demo.luma").read_text(
    encoding="utf-8"
)

# Create the lexer
lexer = Lexer(source)

# Generate tokens
tokens = lexer.tokenize()

# Display tokens
for token in tokens:
    print(
        f"{token.type:<15} "
        f"{str(token.value):<15} "
        f"Line: {token.line:<3} "
        f"Column: {token.column}"
    )
