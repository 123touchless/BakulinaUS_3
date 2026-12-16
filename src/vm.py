

NUM_REGISTERS = 16
MEMORY_SIZE = 65536
WORD_SIZE = 32


class VirtualMachine:

    def __init__(self):
        self.registers = [0] * NUM_REGISTERS
        self.memory = [0] * MEMORY_SIZE
        self.pc = 0
        self.running = False

    def load_program(self, program):

        for i, word in enumerate(program):
            if i < MEMORY_SIZE:
                self.memory[i] = word & 0xFFFFFFFF

    def fetch(self):

        if self.pc < MEMORY_SIZE:
            word = self.memory[self.pc]
            self.pc += 1
            return word
        self.running = False
        return 0

    def get_register(self, addr):

        return self.registers[addr & 0xF]

    def set_register(self, addr, value):

        self.registers[addr & 0xF] = value & 0xFFFFFFFF

    def read_memory(self, addr):

        return self.memory[addr & 0xFFFF]

    def write_memory(self, addr, value):

        self.memory[addr & 0xFFFF] = value & 0xFFFFFFFF

    def run(self):
        self.running = True
        while self.running:
            word = self.fetch()
            opcode = word & 0xF
            self.execute(opcode, word)

    def execute(self, opcode, word):

        raise NotImplementedError(
            f"Opcode {opcode} not implemented"
        )

    def execute(self, opcode, word):

        from src.instructions import (
            decode_load_const,
            decode_read_mem,
            decode_write_mem,
            decode_rot_right,
        )

        if opcode == 9:
            self._exec_load_const(word, decode_load_const)
        elif opcode == 15:
            self._exec_read_mem(word, decode_read_mem)
        elif opcode == 5:
            self._exec_write_mem(word, decode_write_mem)
        elif opcode == 12:
            self._exec_rot_right(word, decode_rot_right)
        else:
            self.running = False

    def _exec_load_const(self, word, decoder):

        reg_addr, constant = decoder(word)
        self.set_register(reg_addr, constant)

    def _exec_read_mem(self, word, decoder):

        src_reg, dst_reg = decoder(word)
        mem_addr = self.get_register(src_reg)
        value = self.read_memory(mem_addr)
        self.set_register(dst_reg, value)

    def _exec_write_mem(self, word, decoder):

        val_reg, mem_addr = decoder(word)
        value = self.get_register(val_reg)
        self.write_memory(mem_addr, value)

    def _exec_rot_right(self, word, decoder):

        val_reg, shift_reg, dst_reg = decoder(word)
        value = self.get_register(val_reg)
        shift = self.get_register(shift_reg) % WORD_SIZE
        result = ((value >> shift)
                  | (value << (WORD_SIZE - shift)))
        result &= 0xFFFFFFFF
        self.set_register(dst_reg, result)