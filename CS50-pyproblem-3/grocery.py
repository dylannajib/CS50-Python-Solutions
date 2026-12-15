from collections import Counter

def clear():
    print("\033c", end="")
clear()

groc_list = []
okgroc = None

print("Dawg: Yo imma count yo shi, list em\n\nYou: Ok here")

while True:
    try:
        if okgroc != None:
            groc_list.append(okgroc)
        counts = Counter(groc_list)
        groc = input("")
        okgroc = groc.upper().replace(".", "")
        if okgroc == None or okgroc == "" or okgroc == "NONE" or okgroc == "NOTHING":
            okgroc = "NOTHINGNESS"
        if okgroc.isdigit() and not okgroc.isalpha() or okgroc == "NUMBERS":
            okgroc = "NUMBER"
    except EOFError:
        print(f"\nDawg: Here you go\n{"\n".join(f"{counts[groc_list]}x {groc_list}" for groc_list in sorted(counts))}\n")
        break