

import os
import struct
import tempfile
from src.vm import VirtualMachine
from src.encoder import (
    encode_load_const,
    encode_read_mem,
    encode_write_mem,
)
from src.interpreter import dump_xml, load_binary


def test_copy_program():
    vm = VirtualMachine()
    program = [
        encode_load_const(0, 10),
        encode_write_mem(0, 100),
        encode_load_const(0, 20),
        encode_write_mem(0, 101),
        encode_load_const(1, 100),
        encode_read_mem(1, 2),
        encode_write_mem(2, 200),
    ]
    vm.load_program(program)
    vm.run()
    assert vm.memory[100] == 10
    assert vm.memory[101] == 20
    assert vm.memory[200] == 10


def test_dump_xml():
    memory = [0] * 256
    memory[10] = 42
    memory[11] = 99

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".xml", delete=False
    ) as f:
        path = f.name

    try:
        dump_xml(memory, 10, 11, path)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert 'address="10"' in content
        assert 'value="42"' in content
        assert 'address="11"' in content
        assert 'value="99"' in content
    finally:
        os.unlink(path)


def test_load_binary_roundtrip():
    words = [0x00003159, 0x0000029F]

    with tempfile.NamedTemporaryFile(
        suffix=".bin", delete=False
    ) as f:
        path = f.name
        for w in words:
            f.write(struct.pack("<I", w))

    try:
        loaded = load_binary(path)
        assert loaded == words
    finally:
        os.unlink(path)