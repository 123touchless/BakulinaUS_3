

import struct
import os
import tempfile
from src.vm import VirtualMachine
from src.interpreter import (
    load_binary,
    load_init,
    dump_xml,
)


def _run_shift_test(asm_path, init_path):

    from src.assembler import (
        parse_assembly,
        encode_ir,
        write_binary,
        write_init,
    )

    with open(asm_path, "r", encoding="utf-8") as f:
        text = f.read()
    ir = parse_assembly(text)
    words, data_recs = encode_ir(ir)

    bin_fd, bin_path = tempfile.mkstemp(suffix=".bin")
    os.close(bin_fd)
    write_binary(words, bin_path)

    vm = VirtualMachine()
    vm.load_program(load_binary(bin_path))
    vm.load_init(load_init(init_path))
    vm.run()

    os.unlink(bin_path)
    return vm


def test_shift_example1():
    base = "examples/shift_test1"
    vm = _run_shift_test(base + ".asm", base + ".init")
    # B[0] = rot_right(A[0]=1, B[0]=1) = 0x80000000
    assert vm.memory[200] == 0x80000000


def test_shift_example2():

    base = "examples/shift_test2"
    vm = _run_shift_test(base + ".asm", base + ".init")
    # B[0] = rot_right(0x80000001, 1) = 0xC0000000
    assert vm.memory[200] == 0xC0000000


def test_shift_example3():

    base = "examples/shift_test3"
    vm = _run_shift_test(base + ".asm", base + ".init")
    # B[0] = rot_right(0xFF, 4) = 0x0F00000F
    assert vm.memory[200] == 0x0F00000F


def test_dump_after_shift():

    base = "examples/shift_test1"
    vm = _run_shift_test(base + ".asm", base + ".init")

    fd, path = tempfile.mkstemp(suffix=".xml")
    os.close(fd)
    try:
        dump_xml(vm.memory, 200, 208, path)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert 'address="200"' in content
        assert 'address="208"' in content
    finally:
        os.unlink(path)