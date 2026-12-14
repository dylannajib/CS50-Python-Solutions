def clear():
    print("\033c", end="")

clear()
yap = input("Dawg: Yo\nYou: ")
attempts = 1

while True:
    clear()
    if yap == "SYBAU":
        print("Dawg: Man fuck you\n")
        print("\033[3mDawg pulls out a glock and peppers you with lead. The two of you live happily ever after...\033[0m")
        print(f"\nAttempts: {attempts}\n")
        break
    elif yap.isupper() and not yap == "SYBAU":
        print(f"Dawg: SHHH!\nYou: Mb. I meant {yap.lower()}")
    attempts += 1
    yap = input("Dawg: Huh?\nYou: ")