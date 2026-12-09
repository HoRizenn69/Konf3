"""Кодирование промежуточного представления в машинный код."""

from src.constants import CMD_SIZE
from src.ir import Instruction


def encode_instruction(inst: Instruction) -> bytes:
    """
    Кодирует команду в CMD_SIZE байт.

    Байт 0 — поле A, байты 1..4 — поле B (uint32, little-endian).
    """
    return bytes([inst.a]) + inst.b.to_bytes(4, "little", signed=False)


def encode_program(instructions: list[Instruction]) -> bytes:
    """Склеивает бинарные команды подряд."""
    chunks = [encode_instruction(item) for item in instructions]
    return b"".join(chunks)


def format_bytes(data: bytes) -> str:
    """Форматирует байты как в тесте спецификации УВМ."""
    parts = [f"0x{b:02X}" for b in data]
    return ", ".join(parts)


def format_instruction_bytes(inst: Instruction) -> str:
    """Байтовое представление одной команды для режима теста."""
    return format_bytes(encode_instruction(inst))