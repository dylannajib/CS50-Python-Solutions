def clear():
    print("\033c", end="")

clear()
yapdeep = input("Philosopluhh: What is the answer to the great question of life, the universe and everything?\n\nYou: ")
attempts_deep = 1

while True:
    clear()
    print(f"You: {yapdeep}\n")
    yapdeep = yapdeep.lower()

    if yapdeep == "42" or yapdeep == "forty-two" or yapdeep == "forty two":
        print(f"Philosopluhh: Yuh\n\nAttempts: {attempts_deep}")
        break
    attempts_deep += 1
    yapdeep = input("Philosopluhh: Nuh-uh\n\nYou: ")