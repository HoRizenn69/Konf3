"""Интеграционные проверки ассемблера."""

from pathlib import Path

from src.assembler import assemble_file
from src.constants import CMD_SIZE, SPEC_COMMAND_COUNT

ROOT = Path(__file__).resolve().parents[1]
SPEC_FILE = ROOT / "examples" / "spec_tests.asm.csv"


def test_spec_file_command_count() -> None:
    result = assemble_file(SPEC_FILE)
    assert result.command_count == SPEC_COMMAND_COUNT
    assert len(result.binary) == SPEC_COMMAND_COUNT * CMD_SIZE