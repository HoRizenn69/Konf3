"""CLI ассемблера УВМ (вариант 16)."""

import argparse
import sys

from src.assembler import (
    assemble_file,
    encode_instructions,
    format_code_test_output,
    format_ir_test_output,
    parse_source_file,
    write_binary,
)

STAGE_IR = "1"
STAGE_CODE = "2"
STAGE_ALL = "all"


def _build_parser() -> argparse.ArgumentParser:
    """Описание аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Ассемблер УВМ (вариант 16), CSV → двоичный код",
    )
    parser.add_argument(
        "--stage",
        choices=[STAGE_IR, STAGE_CODE, STAGE_ALL],
        default=STAGE_ALL,
        help="1 — только IR, 2 — машинный код, all — оба этапа",
    )
    parser.add_argument(
        "source",
        help="Путь к исходному файлу программы (CSV)",
    )
    parser.add_argument(
        "output",
        nargs="?",
        default=None,
        help="Путь к двоичному файлу (обязателен для этапов 2 и all)",
    )
    parser.add_argument(
        "-t",
        "--test",
        action="store_true",
        help="Режим тестирования (формат спецификации УВМ)",
    )
    return parser


def _require_output(stage: str, output: str | None) -> str:
    if output is None:
        msg = "Для этапа %s укажите путь к выходному двоичному файлу"
        raise ValueError(msg % stage)
    return output


def _run_stage_ir(source: str, test: bool) -> None:
    """Этап 1: разбор и вывод IR."""
    instructions = parse_source_file(source)
    if test:
        print(format_ir_test_output(instructions))


def _run_stage_code(source: str, output: str, test: bool) -> None:
    """Этап 2: кодирование и запись бинарного файла."""
    instructions = parse_source_file(source)
    binary = encode_instructions(instructions)
    write_binary(output, binary)
    print(len(instructions))
    if test:
        print(format_code_test_output(instructions))


def _run_stage_all(source: str, output: str, test: bool) -> None:
    """Оба этапа подряд."""
    result = assemble_file(source)
    write_binary(output, result.binary)
    print(result.command_count)
    if test:
        print(format_ir_test_output(result.instructions))
        print(format_code_test_output(result.instructions))


def main(argv: list[str] | None = None) -> int:
    """
    Запускает ассемблирование.

    Returns:
        Код завершения (0 — успех).
    """
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        if args.stage == STAGE_IR:
            _run_stage_ir(args.source, args.test)
        elif args.stage == STAGE_CODE:
            out = _require_output(args.stage, args.output)
            _run_stage_code(args.source, out, args.test)
        else:
            out = _require_output(args.stage, args.output)
            _run_stage_all(args.source, out, args.test)
    except (ValueError, OSError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())