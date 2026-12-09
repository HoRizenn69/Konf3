"""Декодирование машинного кода в IR."""

from src.constants import CMD_SIZE
from src.ir import Instruction


def decode_one(data: bytes, offset: int) -> Instruction:
    chunk = data[offset : offset + CMD_SIZE]
    if len(chunk) != CMD_SIZE:
        raise ValueError("Неполная команда в бинарном файле")
    opcode = chunk[0]
    operand = int.from_bytes(chunk[1:5], "little", signed=False)
    return Instruction(opcode, operand)


def decode_program(data: bytes) -> list[Instruction]:
    if len(data) % CMD_SIZE != 0:
        raise ValueError("Размер файла не кратен 5 байтам")
    items: list[Instruction] = []
    for pos in range(0, len(data), CMD_SIZE):
        items.append(decode_one(data, pos))
    return items