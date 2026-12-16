# Ассемблер и интерпретатор учебной виртуальной машины (УВМ)

## Описание

Инструмент для трансляции и выполнения программ для учебной виртуальной машины.
Вариант №2, этапы 1–5. Приложение реализовано в форме консольного интерфейса (CLI).
Поддерживает 4 команды спецификации УВМ: загрузка константы, чтение/запись памяти,
побитовый циклический сдвиг вправо. Все данные хранятся в 32-битных регистрах
и ячейках памяти.

## Функции

- **CLI-интерфейс** — гибкая настройка параметров через аргументы командной строки.
- **Ассемблер** — трансляция текстового представления команд в машинный код (.bin).
- **Режим тестирования ассемблера** — вывод промежуточного представления (IR)
  и байтовых последовательностей без записи файла.
- **Интерпретатор** — выполнение бинарной программы на модели УВМ.
- **Модель памяти** — единое адресное пространство для команд и данных (65536 ячеек × 32 бита).
- **XML-дамп памяти** — сохранение содержимого памяти после выполнения в формате XML.
- **Директива `.data`** — инициализация памяти начальными значениями.
- **Побитовый циклический сдвиг вправо** — реализация АЛУ-операции ROT_RIGHT.

## Параметры командной строки

### Ассемблер (`src/assembler.py`)

- `input` — путь к исходному файлу с текстом программы (.asm).
- `output` — путь к двоичному файлу-результату (.bin).
- `--test` — флаг

## Примеры использования

```
python -m src.assembler examples/copy_test.asm out/copy.bin --test
```

INSTR opcode=9 mnemonic=LOAD_CONST args=[0, 10]
INSTR opcode=5 mnemonic=WRITE_MEM args=[0, 100]
INSTR opcode=9 mnemonic=LOAD_CONST args=[0, 20]
INSTR opcode=5 mnemonic=WRITE_MEM args=[0, 101]
INSTR opcode=9 mnemonic=LOAD_CONST args=[0, 30]
INSTR opcode=5 mnemonic=WRITE_MEM args=[0, 102]
INSTR opcode=9 mnemonic=LOAD_CONST args=[0, 40]
INSTR opcode=5 mnemonic=WRITE_MEM args=[0, 103]
INSTR opcode=9 mnemonic=LOAD_CONST args=[0, 50]
INSTR opcode=5 mnemonic=WRITE_MEM args=[0, 104]
INSTR opcode=9 mnemonic=LOAD_CONST args=[1, 100]
INSTR opcode=15 mnemonic=READ_MEM args=[1, 2]
INSTR opcode=5 mnemonic=WRITE_MEM args=[2, 200]
INSTR opcode=9 mnemonic=LOAD_CONST args=[1, 101]
INSTR opcode=15 mnemonic=READ_MEM args=[1, 2]
INSTR opcode=5 mnemonic=WRITE_MEM args=[2, 201]
INSTR opcode=9 mnemonic=LOAD_CONST args=[1, 102]
INSTR opcode=15 mnemonic=READ_MEM args=[1, 2]
INSTR opcode=5 mnemonic=WRITE_MEM args=[2, 202]
INSTR opcode=9 mnemonic=LOAD_CONST args=[1, 103]
INSTR opcode=15 mnemonic=READ_MEM args=[1, 2]
INSTR opcode=5 mnemonic=WRITE_MEM args=[2, 203]
INSTR opcode=9 mnemonic=LOAD_CONST args=[1, 104]
INSTR opcode=15 mnemonic=READ_MEM args=[1, 2]
INSTR opcode=5 mnemonic=WRITE_MEM args=[2, 204]
--- Machine words ---
0x00000509: 0x09, 0x05, 0x00, 0x00
0x00003205: 0x05, 0x32, 0x00, 0x00
0x00000a09: 0x09, 0x0a, 0x00, 0x00
0x00003285: 0x85, 0x32, 0x00, 0x00
0x00000f09: 0x09, 0x0f, 0x00, 0x00
0x00003305: 0x05, 0x33, 0x00, 0x00
0x00001409: 0x09, 0x14, 0x00, 0x00
0x00003385: 0x85, 0x33, 0x00, 0x00
0x00001909: 0x09, 0x19, 0x00, 0x00
0x00003405: 0x05, 0x34, 0x00, 0x00
0x00003219: 0x19, 0x32, 0x00, 0x00
0x0000011f: 0x1f, 0x01, 0x00, 0x00
0x00006425: 0x25, 0x64, 0x00, 0x00
0x00003299: 0x99, 0x32, 0x00, 0x00
0x0000011f: 0x1f, 0x01, 0x00, 0x00
0x000064a5: 0xa5, 0x64, 0x00, 0x00
0x00003319: 0x19, 0x33, 0x00, 0x00
0x0000011f: 0x1f, 0x01, 0x00, 0x00
0x00006525: 0x25, 0x65, 0x00, 0x00
0x00003399: 0x99, 0x33, 0x00, 0x00
0x0000011f: 0x1f, 0x01, 0x00, 0x00
0x000065a5: 0xa5, 0x65, 0x00, 0x00
0x00003419: 0x19, 0x34, 0x00, 0x00
0x0000011f: 0x1f, 0x01, 0x00, 0x00
0x00006625: 0x25, 0x66, 0x00, 0x00