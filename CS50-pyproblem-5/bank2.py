def main():
    while True:
        greeting = input("\nGreeting: ")
        if greeting.lower() == "end":
            print("\n")
            break
        moolah = value(greeting)
        print(f"\n{moolah}")


def value(greeting):
    if greeting.lower().startswith("hello"):
        moolah = 0
    elif greeting.lower().startswith("h"):
        moolah = 20
    else:
        moolah = 100
    return moolah

if __name__ == "__main__":
    main()