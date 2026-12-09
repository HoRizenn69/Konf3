"""Точка входа CLI (совместимость с python -m src.main)."""

from src.cli import main

__all__ = ["main"]

if __name__ == "__main__":
    raise SystemExit(main())