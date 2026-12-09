"""Разбор CSV-программ."""

from src.constants import (
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    SPEC_LDA_B,
    SPEC_LDC_B,
)
from src.parser import parse_program

TWO_LINES = 2


def test_mnemonics_and_comments() -> None:
    source = """
    # заголовок
    LDC,48
    LDA,0x293
    """
    items = parse_program(source)
    assert len(items) == TWO_LINES
    assert items[0].a == OP_LOAD_CONST
    assert items[0].b == SPEC_LDC_B
    assert items[1].a == OP_LOAD_MEM
    assert items[1].b == SPEC_LDA_B


def test_numeric_opcode() -> None:
    source = "218, 48\n181,659"
    items = parse_program(source)
    assert items[0].a == OP_LOAD_CONST
    assert items[1].b == SPEC_LDA_B