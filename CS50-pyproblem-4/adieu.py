def clear():
    print("\033c", end="")
clear()

def adieu():
    name_list = []
    name_order = 0

    while True:
        try:
            name = input(f"Name ({name_order + 1}): ")
            if name == None or name == "" or name.replace(" ", "") == "":
                raise ValueError
            else:
                name_list.append(name)
                name_order += 1
        except EOFError:
            if name_order == 0:
                print("\n\n[ERR: Detected 0 Names]\n")
            else:
                if name_order == 1:
                    print(f"\n\nAdieu, adieu to {name_list[0]}!\n")
                elif name_order == 2:
                    print(f"\n\nAdieu, adieu to {name_list[0]} and {name_list[-1]}!\n")
                elif name_order > 2:
                    print(f"\n\nAdieu, adieu to {f", ".join(name_list[0:-1])} and {name_list[-1]}!\n")
                break
        except ValueError:
            print("\n[ERR: Invalid Name]\n")

adieu()