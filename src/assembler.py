"""Сборка: исходный текст → IR → двоичный файл."""

from pathlib import Path

from src.encoder import (
    encode_program,
    format_instruction_bytes,
)
from src.ir import Instruction
from src.parser import parse_file, parse_program


class AssemblyResult:
    """Результат ассемблирования."""

    def __init__(self, instructions: list[Instruction], binary: bytes) -> None:
        self.instructions = instructions
        self.binary = binary

    @property
    def command_count(self) -> int:
        """Число ассемблированных команд."""
        return len(self.instructions)


def assemble_source(source: str) -> AssemblyResult:
    """Ассемблирует программу из текста."""
    instructions = parse_program(source)
    binary = encode_program(instructions)
    return AssemblyResult(instructions, binary)


def parse_source_file(source_path: str | Path) -> list[Instruction]:
    """Этап 1: разбор файла в промежуточное представление."""
    return parse_file(source_path)


def encode_instructions(instructions: list[Instruction]) -> bytes:
    """Этап 2: кодирование IR в машинный код."""
    return encode_program(instructions)


def assemble_file(source_path: str | Path) -> AssemblyResult:
    """Полный цикл: файл → IR → двоичный код."""
    instructions = parse_source_file(source_path)
    binary = encode_instructions(instructions)
    return AssemblyResult(instructions, binary)


def write_binary(path: str | Path, data: bytes) -> None:
    """Записывает двоичный результат."""
    Path(path).write_bytes(data)


def format_ir_test_output(instructions: list[Instruction]) -> str:
    """Текст полей A/B для режима теста (этап 1)."""
    lines = [item.format_fields() for item in instructions]
    return "\n".join(lines)


def format_code_test_output(instructions: list[Instruction]) -> str:
    """Текст байтов для режима теста (этап 2)."""
    lines = [format_instruction_bytes(item) for item in instructions]
    return "\n".join(lines)