import random

def clear():
    print("\033c", end="")
clear()

def get_level():
    level = input("Level: ") - 1
    level = int(level)

def generate_integer(level):
    x_list = {f"x{_}": random.randint(10 ** level, 99 ** level) for _ in range(10)} 
    y_list = {f"y{_}": random.randint(10 ** level, 99 ** level) for _ in range(10)}

def main():
    get_level()
    
    ## This is useless, screw this

if __name__ == "__main__":
    main()