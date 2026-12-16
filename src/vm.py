

NUM_REGISTERS = 16
MEMORY_SIZE = 65536
WORD_SIZE = 32

OPCODE_LOAD_CONST = 9
OPCODE_READ_MEM = 15
OPCODE_WRITE_MEM = 5
OPCODE_ROT_RIGHT = 12

MASK_3BIT = 0x7
MASK_9BIT = 0x1FF
MASK_10BIT = 0x3FF
MASK_18BIT = 0x3FFFF


class VirtualMachine:

    def __init__(self):
        self.registers = [0] * NUM_REGISTERS
        self.memory = [0] * MEMORY_SIZE
        self.pc = 0
        self.running = False

    def load_program(self, words):

        for i, word in enumerate(words):
            if i < MEMORY_SIZE:
                self.memory[i] = word & 0xFFFFFFFF

    def load_init(self, records):

        for addr, value in records:
            if addr < MEMORY_SIZE:
                self.memory[addr] = value & 0xFFFFFFFF

    def fetch(self):

        if self.pc < MEMORY_SIZE:
            word = self.memory[self.pc]
            self.pc += 1
            return word
        self.running = False
        return 0

    def get_reg(self, addr):

        return self.registers[addr & 0xF]

    def set_reg(self, addr, value):

        self.registers[addr & 0xF] = value & 0xFFFFFFFF

    def read_mem(self, addr):

        return self.memory[addr & 0xFFFF]

    def write_mem(self, addr, value):

        self.memory[addr & 0xFFFF] = value & 0xFFFFFFFF

    def run(self):

        self.running = True
        while self.running:
            word = self.fetch()
            opcode = word & 0xF
            self.execute(opcode, word)

    def execute(self, opcode, word):

        if opcode == OPCODE_LOAD_CONST:
            self._exec_load_const(word)
        elif opcode == OPCODE_READ_MEM:
            self._exec_read_mem(word)
        elif opcode == OPCODE_WRITE_MEM:
            self._exec_write_mem(word)
        elif opcode == OPCODE_ROT_RIGHT:
            self._exec_rot_right(word)
        else:
            self.running = False

    def _exec_load_const(self, word):

        reg = (word >> 4) & MASK_3BIT
        const = (word >> 7) & MASK_18BIT
        self.set_reg(reg, const)

    def _exec_read_mem(self, word):

        src = (word >> 4) & MASK_3BIT
        dst = (word >> 7) & MASK_3BIT
        addr = self.get_reg(src)
        val = self.read_mem(addr)
        self.set_reg(dst, val)

    def _exec_write_mem(self, word):

        reg = (word >> 4) & MASK_3BIT
        addr = (word >> 7) & MASK_9BIT
        val = self.get_reg(reg)
        self.write_mem(addr, val)

    def _exec_rot_right(self, word):

        mem_addr = (word >> 4) & MASK_10BIT
        shift_reg = (word >> 14) & MASK_3BIT
        dst_reg = (word >> 17) & MASK_3BIT
        value = self.read_mem(mem_addr)
        shift = self.get_reg(shift_reg) % WORD_SIZE
        result = (
            (value >> shift)
            | (value << (WORD_SIZE - shift))
        ) & 0xFFFFFFFF
        self.set_reg(dst_reg, result)