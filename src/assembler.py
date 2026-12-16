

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

import struct
from src.encoder import ENCODERS


def encode_ir(ir):

    words = []
    data_records = []
    for item in ir:
        if item["type"] == "data":
            data_records.append(item)
        else:
            encoder = ENCODERS[item["mnemonic"]]
            word = encoder(*item["args"])
            words.append(word)
    return words, data_records


def write_binary(words, path):
    with open(path, "wb") as f:
        for word in words:
            f.write(struct.pack("<I", word))


def write_init(data_records, path):
    with open(path, "w", encoding="utf-8") as f:
        for rec in data_records:
            for i, val in enumerate(rec["values"]):
                f.write(f"{rec['addr'] + i} {val}\n")


def print_bytes(words):
    for word in words:
        byte_list = struct.pack("<I", word)
        hex_str = ", ".join(
            f"0x{b:02x}" for b in byte_list
        )
        print(f"0x{word:08x}: {hex_str}")

def main():
    """Точка входа ассемблера."""
    args = parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        text = f.read()

    ir = parse_assembly(text)
    words, data_records = encode_ir(ir)

    if args.test:
        print_ir(ir)
        print("--- Machine words ---")
        print_bytes(words)
    else:
        write_binary(words, args.output)
        init_path = args.output.replace(".bin", ".init")
        write_init(data_records, init_path)
        size = len(words) * 4
        print(f"Written {size} bytes to {args.output}")
        if data_records:
            print(f"Init data: {init_path}")



if __name__ == "__main__":
    main()