import operator

def clear():
    print("\033c", end="")


def fuel_converter_clearing():
    clear()
    fraction = input("Fuel\n(in fraction): ")

    while True:
        clear()
        fraction = fraction.replace(" ", "").replace("_", "")

        try:
            if not "/" in fraction:
                raise ValueError
            x, y = fraction.split("/")
            x = int(x)
            y = int(y)
            if y == 0 or x > y:
                raise ValueError
            answer = float(eval(f"{x}/{y}")) * 100
            answer_rounded = int(answer)
            if answer < 0:
                answer = answer * -1
            if answer_rounded < 0:
                answer_rounded = answer_rounded * -1

            if answer_rounded <= 1:
                status = "E"
                print(f"Fuel\n(in fraction): {fraction}\n(in percent): {answer}%\n(in rounded): {answer_rounded}%\n\nSTATUS: {status}\n")
                break
            elif answer_rounded >= 99:
                status = "F"
                print(f"Fuel\n(in fraction): {fraction}\n(in percent): {answer}%\n(in rounded): {answer_rounded}%\n\nSTATUS: {status}\n")
                break
            else:
                status = None
                print(f"Fuel\n(in fraction): {fraction}\n(in percent): {answer}%\n(in rounded): {answer_rounded}%\n")
                break

        except ValueError:
            clear()
            fraction = input("Invalid fuel input. Try again\n\nFuel\n(in fraction): ")


def fuel_converter_nonclearing():
    fraction = input("Fuel\n(in fraction): ")

    while True:
        fraction = fraction.replace(" ", "").replace("_", "")

        try:
            if not "/" in fraction:
                raise ValueError
            x, y = fraction.split("/")
            x = int(x)
            y = int(y)
            if y == 0 or x > y:
                raise ValueError
            answer = float(eval(f"{x}/{y}")) * 100
            answer_rounded = int(answer)
            if answer < 0:
                answer = answer * -1
            if answer_rounded < 0:
                answer_rounded = answer_rounded * -1

            if answer_rounded <= 1:
                status = "E"
                print(f"Fuel\n(in fraction): {fraction}\n(in percent): {answer}%\n(in rounded): {answer_rounded}%\n\nSTATUS: {status}\n")
                break
            elif answer_rounded >= 99:
                status = "F"
                print(f"Fuel\n(in fraction): {fraction}\n(in percent): {answer}%\n(in rounded): {answer_rounded}\n\nSTATUS: {status}\n")
                break
            else:
                status = None
                print(f"Fuel\n(in fraction): {fraction}\n(in percent): {answer}%\n(in rounded): {answer_rounded}%\n")
                break

        except ValueError:
            fraction = input("Invalid fuel input. Try again\n\nFuel\n(in fraction): ")

fuel_converter_clearing()