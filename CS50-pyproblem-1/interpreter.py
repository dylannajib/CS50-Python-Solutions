import operator

def clear():
    print("\033c", end="")

clear()
expression = input("Expression: ")
x, y, z = expression.split(" ")

while True:
    try:
        x = int(x)
        y == operator
        z = int(z)
        clear()
        print(f"Expression: {expression}\n")
        answer = eval(f"{x} {y} {z}")
        print(f"{answer}\n")
        break
    except ValueError:
        clear()
        expression = input("Invalid expression, try again.\n\nExpression: ")
        x, y, z = expression.split(" ")