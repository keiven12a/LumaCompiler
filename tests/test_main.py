
import pytest

from main import compile_file
from lexer import LexerError
from parser import ParserError
from semantic import SemanticError


def test_compile_file_successfully(tmp_path):
    source_file = tmp_path / "hello.luma"
    output_file = tmp_path / "output" / "hello.py"

    source_file.write_text(
        'int age = 20;\nprint(age);',
        encoding="utf-8"
    )

    compile_file(source_file, output_file)

    assert output_file.exists()

    generated_code = output_file.read_text(encoding="utf-8")

    assert generated_code == "age = 20\nprint(age)"


def test_compile_file_creates_output_directory(tmp_path):
    source_file = tmp_path / "hello.luma"
    output_file = tmp_path / "generated" / "nested" / "hello.py"

    source_file.write_text(
        "int number = 10;",
        encoding="utf-8"
    )

    compile_file(source_file, output_file)

    assert output_file.exists()


def test_compile_file_rejects_invalid_token(tmp_path):
    source_file = tmp_path / "invalid.luma"
    output_file = tmp_path / "invalid.py"

    source_file.write_text(
        "int age = 20 @;",
        encoding="utf-8"
    )

    with pytest.raises(LexerError):
        compile_file(source_file, output_file)


def test_compile_file_rejects_invalid_syntax(tmp_path):
    source_file = tmp_path / "invalid.luma"
    output_file = tmp_path / "invalid.py"

    source_file.write_text(
        "int age = ;",
        encoding="utf-8"
    )

    with pytest.raises(ParserError):
        compile_file(source_file, output_file)


def test_compile_file_rejects_semantic_error(tmp_path):
    source_file = tmp_path / "invalid.luma"
    output_file = tmp_path / "invalid.py"

    source_file.write_text(
        "int age = true;",
        encoding="utf-8"
    )

    with pytest.raises(SemanticError):
        compile_file(source_file, output_file)


def test_compile_file_does_not_generate_output_after_error(tmp_path):
    source_file = tmp_path / "invalid.luma"
    output_file = tmp_path / "output" / "invalid.py"

    source_file.write_text(
        "int age = true;",
        encoding="utf-8"
    )

    with pytest.raises(SemanticError):
        compile_file(source_file, output_file)

    assert not output_file.exists()
