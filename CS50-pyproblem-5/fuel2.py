def main():
    while True:
        fraction = (input("\nFuel\n(in fraction): "))
        if convert(fraction) != None:
            break
        else:
            print("\n[ERR: invalid fuel input]")
            pass
    percentage = convert(fraction)
    gauge = gauger(percentage)
    if gauge != None:
        print(f"(in percent): {percentage}%\n\nGauge: {gauge}\n")
    else:
        print(f"(in percent): {percentage}%\n")

def convert(fraction):
    while True:
        try:
            percentage = None
            if not "/" in fraction:
                raise ValueError
            x, y = fraction.split("/")
            x = int(x)
            y = int(y)
            if x > y:
                raise ValueError
            if x < 0 or y < 0:
                raise ValueError
            if y == 0:
                raise ZeroDivisionError
            percentage = int(eval(f"{x}/{y}") * 100)
            return percentage
        except (ValueError, ZeroDivisionError):
            return percentage

def gauger(percentage):
    gauge = None
    if percentage <= 1:
        gauge = "E"
    elif percentage >= 99:
        gauge = "F"
    return gauge
        
if __name__ == "__main__":
    main()