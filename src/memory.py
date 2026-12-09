"""Единая память команд и данных."""

from dataclasses import dataclass, field


@dataclass
class Memory:
    """Разреженное хранилище 32-битных слов."""

    cells: dict[int, int] = field(default_factory=dict)

    def get(self, address: int) -> int:
        return self.cells.get(address, 0)

    def set(self, address: int, value: int) -> None:
        self.cells[address] = value & 0xFFFFFFFF

    def load_binary(self, data: bytes, start: int = 0) -> int:
        for offset, byte in enumerate(data):
            self.cells[start + offset] = byte
        return len(data)


def seed_cells(mem: Memory, pairs: dict[int, int]) -> None:
    for addr, value in pairs.items():
        mem.set(addr, value)