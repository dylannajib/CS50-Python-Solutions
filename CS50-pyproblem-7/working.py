import sys


def main():
    while True:
        hours = input("\nHours: ")
        if convert(hours) == "Gabagool":
            print("\n[ERR: Pls do XX:XX to YY:YY, w AM and/or PM]")
        else:
            hour1, hour2 = convert(hours)
            sys.exit(f"\n{hour1.strip()} to {hour2.strip()}\n")


def convert(hours):
    try:
        if not "to" in hours.strip():
            raise ValueError
        h1, h2 = hours.strip().lower().split("to")
        if not "am" in h1 and not "pm" in h1:
            raise ValueError
        if not "am" in h2 and not "pm" in h2:
            raise ValueError
        
        if ":" in h1 and ":" in h2:
            hh1, hm1 = h1.split(":")
            hh2, hm2 = h2.split(":")
        else:
            raise ValueError

        if hh1.isalpha() or hm1.replace("am", "").replace("pm", "").isalpha():
            raise ValueError
        if hh2.isalpha() or hm2.replace("am", "").replace("pm", "").isalpha():
            raise ValueError
        
        if "am" in hm1:
            hour1 = f"{hh1}:{hm1.replace("am", "")}"
        elif "pm" in hm1:
            hour1 = f"{str(int(hh1.replace("0", ""))+12)}:{hm1.replace("pm", "")}"
        else:
            raise ValueError

        if "am" in hm2:
            hour2 = f"{hh2}:{hm2.replace("am", "")}"
        elif "pm" in hm2:
            hour2 = f"{str(int(hh2.replace("0", ""))+12)}:{hm2.replace("pm", "")}"
        else:
            raise ValueError

        return hour1, hour2
     
    except ValueError:
        return "Gabagool"


if __name__ == "__main__":
    main()