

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