from bank2 import value, main

def test_value_type():
    hunned_moolah = value("Yo Example")
    wenny_moolah = value("Hi Example")
    nada_moolah = value("Hello Example")
    assert isinstance(hunned_moolah, (int, float))
    assert isinstance(wenny_moolah, (int, float))
    assert isinstance(nada_moolah, (int, float))

def test_value_hello():
    greeting = "hello mang"
    moolah = value("Hello")
    assert str(moolah) == "0"
    assert moolah == 0
    assert moolah == value(greeting)
    assert moolah != value(" hello")
    assert moolah != value("Hey")
    assert moolah != value("lehol")
    assert moolah != value("Gabagool")

def test_value_h():
    greeting = "hey mang"
    moolah = value("Hey")
    assert str(moolah) == "20"
    assert moolah == 20
    assert moolah == value(greeting)
    assert moolah != value(" Hey")
    assert moolah != value("Hello")
    assert moolah != value("yhe")
    assert moolah != value ("Gabagool")

def test_value_noh():
    greeting = "gabagool mang"
    moolah = value("Gabagool")
    assert str(moolah) == "100"
    assert moolah == 100
    assert moolah == value(greeting)
    assert moolah == value(" hey hello")
    assert moolah != value("Hey")
    assert moolah != value("Hello")