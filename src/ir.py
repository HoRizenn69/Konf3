"""Промежуточное представление команд УВМ."""

from dataclasses import dataclass

from src.constants import (
    KNOWN_OPCODES,
    MAX_OPERAND_B,
    STAGE3_OPS,
    STAGE4_OPS,
    VM_STAGE_ALU,
)


@dataclass(frozen=True, slots=True)
class Instruction:
    """Одна команда: поле A (код) и поле B (операнд)."""

    a: int
    b: int

    def __post_init__(self) -> None:
        if self.a not in KNOWN_OPCODES:
            raise ValueError(f"Неизвестный код операции A={self.a}")
        if self.b < 0 or self.b > MAX_OPERAND_B:
            raise ValueError(f"Операнд B вне диапазона: {self.b}")

    def format_fields(self) -> str:
        """Строка полей, как в тесте спецификации УВМ."""
        return f"A={self.a}, B={self.b}"

    def validate_opcode(self, allowed: frozenset[int]) -> None:
        if self.a not in allowed:
            raise ValueError(f"Операция A={self.a} недоступна на этапе")


def allowed_for_vm_stage(stage: int) -> frozenset[int]:
    if stage < VM_STAGE_ALU:
        return STAGE3_OPS
    return STAGE4_OPS