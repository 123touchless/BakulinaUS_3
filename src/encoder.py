

OPCODE_LOAD_CONST = 9
OPCODE_READ_MEM = 15
OPCODE_WRITE_MEM = 5
OPCODE_ROT_RIGHT = 12

MASK_3BIT = 0x7
MASK_9BIT = 0x1FF
MASK_10BIT = 0x3FF
MASK_18BIT = 0x3FFFF


def encode_load_const(reg_addr, constant):

    word = OPCODE_LOAD_CONST
    word |= (reg_addr & MASK_3BIT) << 4
    word |= (constant & MASK_18BIT) << 7
    return word


def encode_read_mem(src_reg, dst_reg):

    word = OPCODE_READ_MEM
    word |= (src_reg & MASK_3BIT) << 4
    word |= (dst_reg & MASK_3BIT) << 7
    return word


def encode_write_mem(val_reg, mem_addr):

    word = OPCODE_WRITE_MEM
    word |= (val_reg & MASK_3BIT) << 4
    word |= (mem_addr & MASK_9BIT) << 7
    return word


def encode_rot_right(mem_addr, shift_reg, dst_reg):

    word = OPCODE_ROT_RIGHT
    word |= (mem_addr & MASK_10BIT) << 4
    word |= (shift_reg & MASK_3BIT) << 14
    word |= (dst_reg & MASK_3BIT) << 17
    return word


ENCODERS = {
    "LOAD_CONST": encode_load_const,
    "READ_MEM": encode_read_mem,
    "WRITE_MEM": encode_write_mem,
    "ROT_RIGHT": encode_rot_right,
}