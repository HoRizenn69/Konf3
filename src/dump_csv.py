"""Дамп памяти в CSV."""

import csv
from pathlib import Path

from src.memory import Memory


def write_dump(path: str | Path, mem: Memory, start: int, end: int) -> None:
    if start > end:
        raise ValueError("Неверный диапазон адресов")
    target = Path(path)
    with target.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["address", "value"])
        for addr in range(start, end + 1):
            writer.writerow([addr, mem.get(addr)])