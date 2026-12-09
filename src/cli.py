"""CLI: этапы 1–5 ассемблера и интерпретатора."""

import argparse
import sys
from collections.abc import Callable
from pathlib import Path

from src.assembler import (
    assemble_file,
    encode_instructions,
    format_code_test_output,
    format_ir_test_output,
    parse_source_file,
    write_binary,
)
from src.constants import (
    CMD_SIZE,
    DEFAULT_DUMP_END,
    DEFAULT_DUMP_START,
    VM_STAGE_ALU,
)
from src.decoder import decode_program
from src.dump_csv import write_dump
from src.interpreter import run_program
from src.memory import Memory, seed_cells

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"


def _parse_init(raw: list[str], mem: Memory) -> None:
    data: dict[int, int] = {}
    for item in raw:
        if "=" not in item:
            raise ValueError(f"Неверный --init: {item}")
        addr, val = item.split("=", 1)
        data[int(addr.strip(), 0)] = int(val.strip(), 0)
    seed_cells(mem, data)


def _asm_stage1(source: str, test: bool) -> None:
    items = parse_source_file(source)
    if test:
        print(format_ir_test_output(items))


def _asm_stage2(source: str, output: str, test: bool) -> None:
    items = parse_source_file(source)
    binary = encode_instructions(items)
    write_binary(output, binary)
    print(len(items))
    if test:
        print(format_code_test_output(items))


def _asm_stages_1_2(source: str, output: str, test: bool) -> None:
    result = assemble_file(source)
    write_binary(output, result.binary)
    print(result.command_count)
    if test:
        print(format_ir_test_output(result.instructions))
        print(format_code_test_output(result.instructions))


def _vm_run(
    program: str,
    dump: str,
    start: int,
    end: int,
    vm_stage: int,
    test: bool,
    init: list[str],
) -> None:
    binary = Path(program).read_bytes()
    decode_program(binary)
    mem = Memory()
    _parse_init(init, mem)
    run_program(binary, mem, vm_stage)
    write_dump(dump, mem, start, end)
    cmd_count = len(binary) // CMD_SIZE
    print(f"commands:{cmd_count} dump:{dump}")
    if test:
        print(f"range:{start}-{end}")


def _memory_range(args: argparse.Namespace) -> tuple[int, int]:
    start = args.range_from
    if start is None:
        start = DEFAULT_DUMP_START
    end = args.range_to
    if end is None:
        end = DEFAULT_DUMP_END
    return start, end


def _need_output(output: str | None) -> str:
    if output is None:
        raise ValueError("Укажите путь к выходному двоичному файлу")
    return output


def _handle_stage1(args: argparse.Namespace) -> None:
    if not args.source:
        raise ValueError("Укажите исходный CSV")
    _asm_stage1(args.source, args.test)


def _handle_stage2(args: argparse.Namespace) -> None:
    if not args.source:
        raise ValueError("Укажите исходный CSV")
    out = _need_output(args.output)
    _asm_stage2(args.source, out, args.test)


def _handle_stage3(args: argparse.Namespace) -> None:
    _handle_vm(args, vm_stage=3)


def _handle_stage4(args: argparse.Namespace) -> None:
    _handle_vm(args, vm_stage=VM_STAGE_ALU)


def _handle_vm(args: argparse.Namespace, vm_stage: int) -> None:
    if not args.source or not args.output:
        raise ValueError("Укажите program.bin и dump.csv")
    lo, hi = _memory_range(args)
    _vm_run(
        args.source,
        args.output,
        lo,
        hi,
        vm_stage,
        args.test,
        args.init,
    )


def _handle_stage5(_args: argparse.Namespace) -> None:
    from src.stage5 import run_stage5

    run_stage5(BUILD)
    print("stage5:done")


def _handle_all(args: argparse.Namespace) -> None:
    if not all([args.source, args.output, args.dump]):
        raise ValueError("all: source output dump [from] [to]")
    lo, hi = _memory_range(args)
    out = _need_output(args.output)
    _asm_stages_1_2(args.source, out, args.test)
    _vm_run(out, args.dump, lo, hi, vm_stage=5, test=args.test, init=args.init)


_HANDLERS: dict[str, Callable[[argparse.Namespace], None]] = {
    "1": _handle_stage1,
    "2": _handle_stage2,
    "3": _handle_stage3,
    "4": _handle_stage4,
    "5": _handle_stage5,
    "all": _handle_all,
}


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="УВМ, вариант 16")
    parser.add_argument(
        "--stage",
        choices=list(_HANDLERS.keys()),
        required=True,
    )
    parser.add_argument("source", nargs="?")
    parser.add_argument("output", nargs="?")
    parser.add_argument("dump", nargs="?")
    parser.add_argument("range_from", nargs="?", type=int)
    parser.add_argument("range_to", nargs="?", type=int)
    parser.add_argument("-t", "--test", action="store_true")
    parser.add_argument(
        "--init",
        action="append",
        default=[],
        metavar="ADDR=VAL",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    try:
        BUILD.mkdir(parents=True, exist_ok=True)
        _HANDLERS[args.stage](args)
    except (ValueError, OSError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())