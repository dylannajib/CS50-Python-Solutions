vowels = ["a", "i", "u", "e", "o", "A", "I", "U", "E", "O"]
i = input("\n")
for vowel in vowels:
    ae = i.replace(vowel, "")
print(f"\nYn: {ae}\n")