def shorten(i):
    vowels = ["a", "i", "u", "e", "o", "A", "I", "U", "E", "O"]
    for vowel in vowels:
        i = i.replace(vowel, "")
    ae = i
    return ae

def main():
    i = input("\n")
    ae = shorten(i)
    print(f"\nYn: {ae}\n")

if __name__ == "__main__":
    main()