from fuel2 import convert, gauger

def test_convert():
    assert convert("101") == None
    assert convert("2/1") == None
    assert convert("A/A") == None
    assert convert("0/0") == None
    assert convert("-1/2") == None
    assert convert("-1/-2") == None
    assert convert("1/2") == 50
    assert isinstance(convert("1/2"), int)

def test_gauger():
    assert gauger(1) == "E"
    assert gauger(0) == "E"
    assert gauger(99) == "F"
    assert gauger(100) == "F"
    assert gauger(50) == None