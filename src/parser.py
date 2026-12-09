"""Разбор исходного текста программы в формате CSV."""

import csv
import io
from pathlib import Path

from src.constants import CSV_COLUMNS, MNEMONIC_TO_OPCODE
from src.ir import Instruction


def _parse_opcode_token(token: str) -> int:
    """Преобразует первое поле CSV в код операции A."""
    text = token.strip()
    if not text:
        raise ValueError("Пустое имя операции")
    upper = text.upper()
    if upper.isdigit():
        return int(upper)
    if upper not in MNEMONIC_TO_OPCODE:
        raise ValueError(f"Неизвестная операция: {text}")
    return MNEMONIC_TO_OPCODE[upper]


def _parse_operand_token(token: str) -> int:
    """Преобразует второе поле CSV в операнд B."""
    text = token.strip()
    if not text:
        raise ValueError("Пустой операнд")
    if text.lower().startswith("0x"):
        value = int(text, 16)
    else:
        value = int(text, 10)
    return value


def parse_csv_line(line: str, line_no: int) -> Instruction | None:
    """
    Разбирает одну строку CSV.

    Returns:
        Instruction или None для пустой/комментарной строки.
    """
    stripped = line.strip()
    if not stripped or stripped.startswith("#"):
        return None
    reader = csv.reader(io.StringIO(stripped))
    row = next(reader)
    if len(row) != CSV_COLUMNS:
        msg = f"Строка {line_no}: ожидаются два поля CSV"
        raise ValueError(msg)
    opcode = _parse_opcode_token(row[0])
    operand = _parse_operand_token(row[1])
    return Instruction(opcode, operand)


def parse_program(source: str) -> list[Instruction]:
    """Разбирает текст программы в список команд."""
    instructions: list[Instruction] = []
    for idx, line in enumerate(source.splitlines(), start=1):
        item = parse_csv_line(line, idx)
        if item is not None:
            instructions.append(item)
    if not instructions:
        raise ValueError("В программе нет команд")
    return instructions


def parse_file(path: str | Path) -> list[Instruction]:
    """Читает файл и возвращает список команд."""
    text = Path(path).read_text(encoding="utf-8")
    return parse_program(text)