import random

def clear():
    print("\033c", end="")
clear()

def guessing_game():
    level = input("Level: ")
    while True:
        try:
            print("")
        except ValueError:
            print("")
