import validators, sys

def main():
    while True:
        email = input("\nEmail: ")
        if valider(email) != False:
            sys.exit("\nValid\n")
        else:
            print("\n[ERR: Invalid Email]")


def valider(email):
    if not "@" in email:
        return False
    if not validators.email(email):
        return False
    domain = email.split("@")[-1]
    if not validators.domain(domain):
        return False

if __name__ == "__main__":
    main()