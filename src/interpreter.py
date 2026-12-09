"""Интерпретатор УВМ (вариант 16)."""

from src.constants import (
    CMD_SIZE,
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_SGN,
    OP_STORE_MEM,
)
from src.decoder import decode_one
from src.ir import Instruction, allowed_for_vm_stage
from src.memory import Memory


def sign32(value: int) -> int:
    raw = value & 0xFFFFFFFF
    if raw & 0x80000000:
        raw -= 0x100000000
    if raw > 0:
        return 1
    if raw < 0:
        return -1
    return 0


class VirtualMachine:
    """Исполнение команд из бинарного образа."""

    def __init__(self, program_size: int) -> None:
        self.program_size = program_size
        self.acc = 0
        self.pc = 0
        self._allowed = allowed_for_vm_stage(4)

    def configure_stage(self, vm_stage: int) -> None:
        self._allowed = allowed_for_vm_stage(vm_stage)

    def step(self, binary: bytes, mem: Memory) -> None:
        inst = decode_one(binary, self.pc)
        inst.validate_opcode(self._allowed)
        self._exec(inst, mem)
        self.pc += CMD_SIZE

    def _exec(self, inst: Instruction, mem: Memory) -> None:
        if inst.a == OP_LOAD_CONST:
            self.acc = inst.b
        elif inst.a == OP_LOAD_MEM:
            addr = (self.acc + inst.b) & 0xFFFFFFFF
            self.acc = mem.get(addr)
        elif inst.a == OP_STORE_MEM:
            mem.set(inst.b, self.acc)
        elif inst.a == OP_SGN:
            self.acc = sign32(mem.get(inst.b))
        else:
            raise ValueError(f"Неизвестная операция A={inst.a}")


def run_program(
    binary: bytes,
    mem: Memory,
    vm_stage: int,
    load_addr: int = 0,
) -> None:
    prog_len = mem.load_binary(binary, load_addr)
    vm = VirtualMachine(prog_len)
    vm.configure_stage(vm_stage)
    while vm.pc < prog_len:
        vm.step(binary, mem)