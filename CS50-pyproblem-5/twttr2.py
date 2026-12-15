def ear():
    i = input("\n")
    return i

def shorten():
    i = ear()
    vowels = ["a", "i", "u", "e", "o", "A", "I", "U", "E", "O"]
    for vowel in vowels:
        i = i.replace(vowel, "")
    ae = i
    return ae

def mouth():
    ae = shorten()
    print(f"\nYn: {ae}\n")

if __name__ == "__main__":
    mouth()