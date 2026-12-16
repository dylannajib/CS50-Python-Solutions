import string
from twttr2 import shorten

def test_shorten_vowels():
    Ae = shorten("Example")
    ae = shorten("example")
    vowels = ["a", "i", "u", "e", "o", "A", "I", "U", "E", "O"]
    for vowel in vowels:
        assert vowel not in Ae
        assert vowel not in ae
    assert Ae == ae == "xmpl"

def test_shorten_novowels():
    y = shorten("Why")
    Y = shorten("WhY")
    assert y == "Why"
    assert Y == "WhY"
    assert y != Y

def test_shorten_puncs():
    puncs = list(string.punctuation)
    punk = shorten("We're/we are, not 'were'. Ok?!")
    assert punk == "W'r/w r, nt 'wr'. k?!"
    assert any(punc in punk for punc in puncs)

def test_shorten_numb():
    numb = shorten("123")
    numers = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    assert numb == "123"
    assert any(numer in numb for numer in numers)