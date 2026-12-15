def clear():
    print("\033c", end="")

clear()
yapplay = input("You: Repeat after me, okay?\nBaby: Ok\nYou: ")
attempts_play = 1

while True:
    clear()
    yapplay = yapplay.lower()

    if yapplay == "you're adopted" or yapplay == "you are adopted" or yapplay == "youre adopted":
        print("\033[3mBawling his brains out, the baby bought a noose from ebay and hung himself. You live happily ever after.\003[0m")
        print(f"\nAttempts: {attempts_play}\n")
        break
    attempts_play += 1
    yapplay = yapplay.replace(", ", " ").replace(". ", " ").replace(".", " ").replace(" ", "... ")
    yapplay = input(f"Baby: {yapplay}\nYou: ")