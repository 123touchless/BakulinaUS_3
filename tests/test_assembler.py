

from src.assembler import parse_assembly


def test_parse_load_const():
    text = "LOAD_CONST 5, 98"
    ir = parse_assembly(text)
    assert len(ir) == 1
    assert ir[0]["opcode"] == 9
    assert ir[0]["args"] == [5, 98]


def test_parse_read_mem():
    text = "READ_MEM 1, 5"
    ir = parse_assembly(text)
    assert ir[0]["opcode"] == 15
    assert ir[0]["args"] == [1, 5]


def test_parse_write_mem():
    text = "WRITE_MEM 2, 236"
    ir = parse_assembly(text)
    assert ir[0]["opcode"] == 5
    assert ir[0]["args"] == [2, 236]


def test_parse_rot_right():
    text = "ROT_RIGHT 219, 2, 5"
    ir = parse_assembly(text)
    assert ir[0]["opcode"] == 12
    assert ir[0]["args"] == [219, 2, 5]


def test_parse_data_directive():
    text = ".data 100 10 20 30"
    ir = parse_assembly(text)
    assert ir[0]["type"] == "data"
    assert ir[0]["addr"] == 100
    assert ir[0]["values"] == [10, 20, 30]


def test_parse_comments():
    text = "# comment\nLOAD_CONST 0, 1"
    ir = parse_assembly(text)
    assert len(ir) == 1


def test_spec_load_const():
    text = "LOAD_CONST 5, 98"
    ir = parse_assembly(text)
    assert ir[0]["opcode"] == 9
    assert ir[0]["args"] == [5, 98]


def test_spec_read_mem():

    text = "READ_MEM 1, 5"
    ir = parse_assembly(text)
    assert ir[0]["opcode"] == 15


def test_spec_write_mem():

    text = "WRITE_MEM 2, 236"
    ir = parse_assembly(text)
    assert ir[0]["opcode"] == 5


def test_spec_rot_right():

    text = "ROT_RIGHT 219, 2, 5"
    ir = parse_assembly(text)
    assert ir[0]["opcode"] == 12
    assert ir[0]["args"] == [219, 2, 5]