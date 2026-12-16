

from src.vm import VirtualMachine
from src.encoder import (
    encode_load_const,
    encode_write_mem,
    encode_rot_right,
)


def test_rot_right_basic():
    vm = VirtualMachine()
    vm.memory[50] = 0x80000001
    vm.registers[1] = 1

    program = [encode_rot_right(50, 1, 2)]
    vm.load_program(program)
    vm.run()
    assert vm.registers[2] == 0xC0000000


def test_rot_right_zero_shift():
    vm = VirtualMachine()
    vm.memory[10] = 0xDEADBEEF
    vm.registers[0] = 0

    program = [encode_rot_right(10, 0, 1)]
    vm.load_program(program)
    vm.run()
    assert vm.registers[1] == 0xDEADBEEF


def test_rot_right_full_cycle():
    vm = VirtualMachine()
    vm.memory[10] = 0x12345678
    vm.registers[0] = 32

    program = [encode_rot_right(10, 0, 1)]
    vm.load_program(program)
    vm.run()
    assert vm.registers[1] == 0x12345678


def test_rot_right_save_to_mem():
    vm = VirtualMachine()
    vm.memory[50] = 0x80000001

    program = [
        encode_load_const(1, 1),
        encode_rot_right(50, 1, 2),
        encode_write_mem(2, 60),
    ]
    vm.load_program(program)
    vm.run()
    assert vm.memory[60] == 0xC0000000