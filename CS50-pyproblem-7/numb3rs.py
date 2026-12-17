import re
import sys


def main():
    while True:
        ip = input("\nIPv4 Address: ")
        if validate(ip) == True:
            sys.exit(f"\n{validate(ip)}\n")
        else:
            print("\n[ERR: Invalid IPv4 Address]")


def validate(ip):
    numerange = list(range(0, 255+1))
    x = f"({'|'.join(str(numer) for numer in numerange)})"
    if re.search(fr"{x}.{x}.{x}.{x}", ip):
        return True
    else:
        return False


if __name__ == "__main__":
    main()