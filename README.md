# Ассемблер и интерпретатор УВМ — вариант 16 (ИКБО-63-25)

Python 3.10+: CSV-ассемблер, IR, машинный код (5 байт на команду),
интерпретатор с **единой памятью**, дамп в **CSV**.

Структура репозитория соответствует требованиям практикума: `README.md`,
`.gitignore`, каталоги `src/` и `tests/`, скрипты `run.sh` / `run.bat`.

## Команды УВМ

| Мнемоника | A | Действие |
| --- | ---: | --- |
| `LDC` | 218 | константа → аккумулятор |
| `LDA` | 181 | `mem[acc+B]` → аккумулятор |
| `STA` | 190 | аккумулятор → `mem[B]` |
| `SGN` | 242 | `sgn(mem[B])` → аккумулятор |

Формат CSV (две колонки, комментарии `#`):

```csv
LDC,48
LDA,659
STA,212
SGN,96
```

Код команды: байт `A` + поле `B` (`uint32`, little-endian).

## Запуск этапов

Первый аргумент `run.sh` / `run.bat`: `1` … `5` или `all`.

| Этап | Назначение |
| --- | --- |
| 1 | разбор CSV → IR (`--test`: поля `A=…, B=…`) |
| 2 | `.bin`, в stdout **число команд** (`--test`: байты) |
| 3 | интерпретатор LDC/LDA/STA, дамп CSV |
| 4 | + операция `SGN` |
| 5 | `sgn()` по вектору длины 7 + 3 демо → `build/` |
| all | сборка + полный прогон + дамп |

**1 — IR**

```bash
./run.sh 1 examples/spec_tests.asm.csv --test
```

**2 — машинный код**

```bash
./run.sh 2 examples/spec_tests.asm.csv build/spec.bin --test
```

**3 — копирование массива**

```bash
./run.sh 2 examples/copy_array.csv build/copy.bin
./run.sh 3 build/copy.bin build/copy.csv 1000 2005 \
  --init 1000=11 --init 1001=22 --init 1002=33
```

**4 — sgn()**

```bash
./run.sh 2 examples/sgn_demo.csv build/sgn.bin
./run.sh 4 build/sgn.bin build/sgn.csv 100 105 --init 100=-5
```

**5 — тестовая задача**

```bash
./run.sh 5
```

**Все этапы**

```bash
./run.sh all examples/spec_tests.asm.csv build/out.bin build/out.csv 0 512
```

В Git Bash пути с `/`.

## Модули

| Файл | Роль |
| --- | --- |
| `src/parser.py` | CSV → IR |
| `src/encoder.py` / `decoder.py` | код ↔ IR |
| `src/interpreter.py` | цикл УВМ |
| `src/dump_csv.py` | дамп памяти |
| `src/cli.py` | этапы 1–5, `all` |

## Сборка и тесты

```bash
python -m venv .venv
pip install -r requirements.txt
./run.sh
```

Или: `python -m pytest tests -q`.