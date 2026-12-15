import random

def clear():
    print("\033c", end="")
clear()

def guessing_game():
    level = input("Enter a number...\n\nLevel: ")
    while True:
        level.replace(" ", "")
        try:
            if not level.isdigit():
                raise ValueError
            break
        except ValueError:
            clear()
            level = input("Hey fuck you too, buddy\n\nLevel: ")
    
    level = int(level)
    if level == "" or level == None:
        level = 0
    if level >= 0:
        correct = random.randint(0, level)
    elif level < 0:
        correct = random.randint(level, 0)

    attempts = 0

    clear()

    guess = input(f"Level: {level}\n\nDawg: Ok so I'm thinking between the number 0 and {level}. Guess\n\nAttempts: {attempts}\n\n")
    while True:
        try:
            clear()
            attempts += 1
            if int(guess) != correct:
                raise ValueError
            print(f"Level: {level}\n\nDawg: That's right. Took you long enough\n\nAttempts: {attempts}\n")
            break

        except ValueError:
            if int(guess) < correct:
                guess = input(f"Level: {level}\n\nDawg: Nuh-uh, too small\n\nAttempts: {attempts}\n\n")
            elif int(guess) > correct:
                guess = input(f"Level: {level}\n\nDawg: Nuh-uh, too large\n\nAttempts: {attempts}\n\n")

        except EOFError or KeyboardInterrupt:
            clear()
            print("Level: {level}\n\nDawg: Lmao ragequit noob\n")
            break

    return attempts

if __name__ == "__main__":
    guessing_game()