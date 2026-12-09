"""Этап 5: sgn() по вектору и три демонстрации."""

from pathlib import Path

from src.assembler import encode_instructions, parse_source_file, write_binary
from src.dump_csv import write_dump
from src.interpreter import run_program
from src.memory import Memory, seed_cells

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def _run_example(
    name: str,
    build_dir: Path,
    init: dict[int, int],
    start: int,
    end: int,
) -> None:
    asm = EXAMPLES / name
    blob = encode_instructions(parse_source_file(asm))
    bin_path = build_dir / (name + ".bin")
    csv_path = build_dir / (name + ".csv")
    write_binary(bin_path, blob)
    mem = Memory()
    seed_cells(mem, init)
    run_program(blob, mem, vm_stage=5)
    write_dump(csv_path, mem, start, end)


def run_stage5(build_dir: Path) -> None:
    build_dir.mkdir(parents=True, exist_ok=True)
    vector = {500 + i: v for i, v in enumerate([5, -3, 0, 9, -1, 0, 7])}
    _run_example("task_sgn_vector.csv", build_dir, vector, 500, 510)
    _run_example("demo_copy.csv", build_dir, {800: 1, 801: 2, 802: 3}, 800, 905)
    _run_example(
        "demo_sgn_mixed.csv",
        build_dir,
        {600: -10, 601: 4},
        600,
        605,
    )
    _run_example("demo_sgn_zero.csv", build_dir, {700: 0}, 700, 702)