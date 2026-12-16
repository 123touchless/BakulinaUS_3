

import argparse
import sys

OPCODES = {
    "LOAD_CONST": 9,
    "READ_MEM": 15,
    "WRITE_MEM": 5,
    "ROT_RIGHT": 12,
}


def parse_args():
    parser = argparse.ArgumentParser(
        description="UVM Assembler"
    )
    parser.add_argument("input", help="Input .asm file")
    parser.add_argument("output", help="Output .bin file")
    parser.add_argument(
        "--test",
        action="store_true",
        help="Test mode: print IR",
    )
    return parser.parse_args()


def parse_line(line):

    line = line.strip()
    if not line or line.startswith("#"):
        return None

    if line.startswith(".data"):
        parts = line.split()
        addr = int(parts[1])
        values = [int(v) for v in parts[2:]]
        return {
            "type": "data",
            "addr": addr,
            "values": values,
        }

    parts = line.replace(",", " ").split()
    mnemonic = parts[0].upper()
    args = [int(a) for a in parts[1:]]

    return {
        "type": "instruction",
        "opcode": OPCODES.get(mnemonic),
        "mnemonic": mnemonic,
        "args": args,
    }


def parse_assembly(text):

    ir = []
    for line in text.splitlines():
        parsed = parse_line(line)
        if parsed is not None:
            ir.append(parsed)
    return ir


def print_ir(ir):

    for item in ir:
        if item["type"] == "data":
            print(
                f"DATA addr={item['addr']} "
                f"values={item['values']}"
            )
        else:
            print(
                f"INSTR opcode={item['opcode']} "
                f"mnemonic={item['mnemonic']} "
                f"args={item['args']}"
            )


def main():
    args = parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        text = f.read()

    ir = parse_assembly(text)

    if args.test:
        print_ir(ir)
    else:
        print(f"Parsed {len(ir)} items")


if __name__ == "__main__":
    main()