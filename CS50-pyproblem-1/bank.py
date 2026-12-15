def clear():
    print("\033c", end="")

clear()
attempts_bank = 1
bogan_money = 0
yapbank = input("\033[3mSome bogan walks into the bank. Greet him or you'll lose your job.\033[0m\n\nYou: ")

while True:
    clear()
    print(f"You: {yapbank}\n")

    if "hello" in yapbank.lower():
        print(f"Bogan: Sod off, you dog cunt\n\n\033[3mAlas, the bogan perished before your eyes. You never saw his crusty ahh again.\033[0m\n")
        print(f"Attempts: {attempts_bank}")
        print(f"Losses: ${bogan_money}\n")
        if bogan_money >= 1000:
            print("\033[3mYou lost the bank too much money. They decided to move on without you so now you're homeless\nin the swamps of Queensland. There, you get jumped by a gang of crocodiles and die. \n\nShould've voted for Bob Katter, huh?\n\033[0m")
        break
    elif yapbank.lower().startswith("h"):
        print("\033[3mA $20 bill flies out of the register into the bogan's pocket. He walks out without uttering a word.")
        bogan_money += 20
    else:
        print("\033[3mA $100 bill flies out of the register into the bogan's pocket. He walks out with a bunch of giggles.")
        bogan_money += 100
    attempts_bank += 1
    yapbank = input("\033[3mLater, you saw this bogan again.\033[0m\n\nYou: ")