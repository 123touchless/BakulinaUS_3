

import argparse
import struct
import sys

from src.vm import VirtualMachine


def parse_args():
    parser = argparse.ArgumentParser(
        description="UVM Interpreter"
    )
    parser.add_argument("binary", help="Binary .bin file")
    parser.add_argument("dump", help="Output XML dump file")
    parser.add_argument(
        "--init", default=None, help="Init data file"
    )
    parser.add_argument(
        "--range",
        default="0,255",
        help="Memory range for dump",
    )
    return parser.parse_args()


def load_binary(path):

    words = []
    with open(path, "rb") as f:
        data = f.read(4)
        while data:
            word = struct.unpack("<I", data)[0]
            words.append(word)
            data = f.read(4)
    return words


def load_init(path):

    records = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                parts = line.split()
                addr = int(parts[0])
                val = int(parts[1])
                records.append((addr, val))
    return records


def dump_xml(memory, start, end, path):

    lines = ['<?xml version="1.0" '
             'encoding="UTF-8"?>']
    lines.append("<memory>")
    for addr in range(start, end + 1):
        lines.append(
            f'  <cell address="{addr}" '
            f'value="{memory[addr]}"/>'
        )
    lines.append("</memory>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():

    args = parse_args()

    words = load_binary(args.binary)
    vm = VirtualMachine()
    vm.load_program(words)

    if args.init:
        records = load_init(args.init)
        vm.load_init(records)

    vm.run()

    range_parts = args.range.split(",")
    start = int(range_parts[0])
    end = int(range_parts[1])
    dump_xml(vm.memory, start, end, args.dump)
    print(f"Dump saved to {args.dump}")


if __name__ == "__main__":
    main()