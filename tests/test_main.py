"""Проверка CLI и режимов этапов."""

from pathlib import Path

from src.main import main

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / "examples" / "spec_tests.asm.csv"


def test_stage1_test_mode_only_ir(tmp_path: Path, capsys) -> None:
    code = main([str(SPEC), "--stage", "1", "--test"])
    captured = capsys.readouterr()
    assert code == 0
    assert captured.out.strip().startswith("A=218, B=48")
    assert "0xDA" not in captured.out
    assert not (tmp_path / "prog.bin").exists()


def test_stage2_writes_binary(tmp_path: Path, capsys) -> None:
    out = tmp_path / "prog.bin"
    code = main([str(SPEC), str(out), "--stage", "2", "--test"])
    captured = capsys.readouterr()
    assert code == 0
    assert out.exists()
    assert captured.out.splitlines()[0] == "4"
    assert "0xDA, 0x30" in captured.out
    assert "A=218" not in captured.out


def test_stage_all_combined(tmp_path: Path, capsys) -> None:
    out = tmp_path / "prog.bin"
    dump = tmp_path / "mem.csv"
    code = main(
        [
            "--stage",
            "all",
            str(SPEC),
            str(out),
            str(dump),
            "0",
            "64",
            "--test",
        ],
    )
    captured = capsys.readouterr()
    assert code == 0
    assert out.exists()
    assert dump.exists()
    assert "A=218, B=48" in captured.out
    assert "0xDA, 0x30" in captured.out


def test_stage2_requires_output(capsys) -> None:
    code = main(["--stage", "2", str(SPEC)])
    captured = capsys.readouterr()
    assert code == 1
    assert "двоичному" in captured.err


def test_stage3_dump(tmp_path: Path) -> None:
    copy = ROOT / "examples" / "copy_array.csv"
    prog = tmp_path / "c.bin"
    dump = tmp_path / "m.csv"
    main(["--stage", "2", str(copy), str(prog)])
    code = main(
        [
            "--stage",
            "3",
            str(prog),
            str(dump),
            "2000",
            "2002",
            "--init",
            "1000=1",
        ],
    )
    assert code == 0
    assert "address,value" in dump.read_text(encoding="utf-8")