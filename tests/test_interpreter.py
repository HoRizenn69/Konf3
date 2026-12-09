"""Интерпретатор и sgn()."""

from pathlib import Path

from src.assembler import encode_instructions, parse_source_file
from src.constants import (
    MAX_OPERAND_B,
    OP_SGN,
    OP_STORE_MEM,
    VM_STAGE_ALU,
)
from src.interpreter import run_program, sign32
from src.ir import Instruction
from src.memory import Memory, seed_cells

ROOT = Path(__file__).resolve().parents[1]
COPY = ROOT / "examples" / "copy_array.csv"

ADDR_SRC0 = 1000
ADDR_SRC1 = 1001
ADDR_SRC2 = 1002
ADDR_DST0 = 2000
ADDR_DST2 = 2002
VAL_ELEM0 = 11
VAL_ELEM1 = 22
VAL_ELEM2 = 33
VM_STAGE_MEMORY = 3

ADDR_SGN_IN = 50
ADDR_SGN_OUT = 51
SAMPLE_NEG_SIX = 0xFFFFFFF6
ZERO = 0
SIGN_NEGATIVE = -1


def test_copy_array() -> None:
    blob = encode_instructions(parse_source_file(COPY))
    mem = Memory()
    seed_cells(
        mem,
        {ADDR_SRC0: VAL_ELEM0, ADDR_SRC1: VAL_ELEM1, ADDR_SRC2: VAL_ELEM2},
    )
    run_program(blob, mem, vm_stage=VM_STAGE_MEMORY)
    assert mem.get(ADDR_DST0) == VAL_ELEM0
    assert mem.get(ADDR_DST2) == VAL_ELEM2


def test_sign_helper() -> None:
    assert sign32(ZERO) == ZERO
    assert sign32(MAX_OPERAND_B) == SIGN_NEGATIVE


def test_sgn_stage4() -> None:
    blob = encode_instructions(
        [
            Instruction(OP_SGN, ADDR_SGN_IN),
            Instruction(OP_STORE_MEM, ADDR_SGN_OUT),
        ],
    )
    mem = Memory()
    seed_cells(mem, {ADDR_SGN_IN: SAMPLE_NEG_SIX})
    run_program(blob, mem, vm_stage=VM_STAGE_ALU)
    assert mem.get(ADDR_SGN_OUT) == MAX_OPERAND_B