"""Проверка кодирования команд УВМ."""

from src.constants import (
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_SGN,
    OP_STORE_MEM,
)
from src.encoder import encode_instruction, format_bytes
from src.ir import Instruction

SPEC_BYTES = [
    (OP_LOAD_CONST, 48, bytes([0xDA, 0x30, 0x00, 0x00, 0x00])),
    (OP_LOAD_MEM, 659, bytes([0xB5, 0x93, 0x02, 0x00, 0x00])),
    (OP_STORE_MEM, 212, bytes([0xBE, 0xD4, 0x00, 0x00, 0x00])),
    (OP_SGN, 96, bytes([0xF2, 0x60, 0x00, 0x00, 0x00])),
]


def test_spec_encoding() -> None:
    for opcode, operand, expected in SPEC_BYTES:
        inst = Instruction(opcode, operand)
        assert encode_instruction(inst) == expected


def test_format_bytes_matches_spec() -> None:
    inst = Instruction(OP_LOAD_CONST, 48)
    text = format_bytes(encode_instruction(inst))
    assert text == "0xDA, 0x30, 0x00, 0x00, 0x00"