
import struct
from src.encoder import (
    encode_load_const,
    encode_read_mem,
    encode_write_mem,
    encode_rot_right,
)


def test_encode_load_const_spec():
    word = encode_load_const(5, 98)
    assert word == 0x00003159
    raw = struct.pack("<I", word)
    assert raw == bytes([0x59, 0x31, 0x00, 0x00])


def test_encode_read_mem_spec():
    word = encode_read_mem(1, 5)
    assert word == 0x0000029F
    raw = struct.pack("<I", word)
    assert raw == bytes([0x9F, 0x02, 0x00, 0x00])


def test_encode_write_mem_spec():
    word = encode_write_mem(2, 236)
    assert word == 0x00007625
    raw = struct.pack("<I", word)
    assert raw == bytes([0x25, 0x76, 0x00, 0x00])


def test_encode_rot_right_spec():
    word = encode_rot_right(216, 2, 5)
    assert word == 0x000A8D8C
    raw = struct.pack("<I", word)
    assert raw == bytes([0x8C, 0x8D, 0x0A, 0x00])