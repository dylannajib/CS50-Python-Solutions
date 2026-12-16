import string, random
from plate2 import is_valid

def test_case_validity():
    assert not is_valid("Gbgool")
    assert not is_valid("gbgool")
    assert is_valid("GBGOOL")

def test_type_validity():
    assert not is_valid("67RIZZ")
    assert not is_valid("6ZRIZZ")
    assert not is_valid("S7RIZZ")
    assert not is_valid("SZ RIZ")
    assert is_valid("SZRIZZ")

def test_punc_validity():
    puncs = list(string.punctuation)
    for punc in puncs:
        plate = list(punc + "RIZZ")
        random.shuffle(plate)
        assert not is_valid("".join(plate))


def test_length_validity():
    assert not is_valid("GABAGOOL")
    assert not is_valid("E")
    assert not is_valid("")
    assert is_valid("EZ")