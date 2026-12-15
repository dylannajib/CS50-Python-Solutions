## pip install pyhumps first

from humps import decamelize

def clear():
    print("\033c",end="")

clear()
camelCase = input("Hi, I make camels into snakes\n\ncamelCase: ")

while True:
    try:
        if not camelCase[0].islower() or not camelCase.isalnum() or not any(char.isupper() for char in camelCase):
            raise ValueError
        snake_case = decamelize(camelCase)
        clear()
        print(f"Here u go\n\ncamelCase = {camelCase}\n\nsnake_case = {snake_case}\n")
        break
    except ValueError:
        clear()
        camelCase = input("Cmon bruh, it's been a long day for me\n\ncamelCase: ")