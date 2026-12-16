import string

def clear():
    print("\033c",end="")

clear()

def main():
    while True:
        try:
            plate = input("Plate: ")
            if is_valid(plate) == True:
                clear()
                print(f"Plate: {plate}\n")
                print("Valid\n")
                break
            else:
                raise ValueError
        except ValueError:
            clear()
            print(f"Plate: {plate}\n")
            print("Invalid\n")

def is_valid(plate):
    puncs = list(string.punctuation)
    if not plate.isupper():
        return False
    if len(plate) < 2 or len(plate) > 6:
        return False
    if not plate[0].isalpha() or not plate[1].isalpha():
        return False
    if not plate.isalnum():
        return False

    if len(plate) % 2 == 0:
        middle = len(plate)//2
    elif len(plate) % 2 != 0:
        middle = len(plate)//2 + 1
    if not plate[0:middle].isalpha():
        return False
    
    for num in plate:
        if num.isdigit():
            if num == "0":
                return False
            if not isinstance(plate[-1], (int, float)):
                return False
            break

    if any(punc in plate for punc in puncs):
        return False
    
    return True

main()