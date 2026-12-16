

MASK_4BIT = 0xF
MASK_3BIT = 0x7
MASK_18BIT = 0x3FFFF
MASK_10BIT = 0x3FF


def decode_load_const(word):

    reg_addr = (word >> 4) & MASK_3BIT
    constant = (word >> 7) & MASK_18BIT
    return reg_addr, constant


def decode_read_mem(word):

    src_reg = (word >> 4) & MASK_3BIT
    dst_reg = (word >> 7) & MASK_3BIT
    return src_reg, dst_reg


def decode_write_mem(word):

    val_reg = (word >> 4) & MASK_3BIT
    mem_addr = (word >> 7) & 0x1FF
    return val_reg, mem_addr


def decode_rot_right(word):

    val_reg = (word >> 4) & MASK_10BIT
    shift_reg = (word >> 14) & MASK_3BIT
    dst_reg = (word >> 17) & MASK_3BIT
    return val_reg, shift_reg, dst_reg


def encode_load_const(reg_addr, constant):

    word = 9
    word |= (reg_addr & MASK_3BIT) << 4
    word |= (constant & MASK_18BIT) << 7
    return word


def encode_read_mem(src_reg, dst_reg):

    word = 15
    word |= (src_reg & MASK_3BIT) << 4
    word |= (dst_reg & MASK_3BIT) << 7
    return word


def encode_write_mem(val_reg, mem_addr):

    word = 5
    word |= (val_reg & MASK_3BIT) << 4
    word |= (mem_addr & 0x1FF) << 7
    return word


def encode_rot_right(val_reg, shift_reg, dst_reg):

    word = 12
    word |= (val_reg & MASK_10BIT) << 4
    word |= (shift_reg & MASK_3BIT) << 14
    word |= (dst_reg & MASK_3BIT) << 17
    return word