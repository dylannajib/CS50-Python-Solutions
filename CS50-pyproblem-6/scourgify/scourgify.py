import os, sys, csv
from tabulate import tabulate

def spellcheck(victim, effect):
    try:
        if len(sys.argv) != 3:
            raise ValueError
        if not os.path.isfile(victim):
            raise FileNotFoundError
        if os.path.isfile(effect):
            raise FileExistsError
        if not victim.endswith(".csv") or not effect.endswith(".csv"):
            raise ValueError
        return True
    except ValueError:
        if len(sys.argv) > 3:
            sys.exit("[ERR: Too many command-line arguments]")
        elif len(sys.argv) < 3:
            sys.exit("[ERR: Too few command-line arguments]")
        if not victim.endswith(".csv") or not effect.endswith(".csv"):
            sys.exit("[ERR: Only works with .csv]")
        else:
            sys.exit("[ERR: Invalid command-line argument(s)]")
    except FileNotFoundError:
        sys.exit("[ERR: File/directory not found (command-line argument 1)]")
    except FileExistsError:
        sys.exit("[ERR: File already exists (command-line argument 2)]")

def spellmagic(victim, effect):
    if spellcheck(victim, effect) == True:
        with open(victim) as vicfile:
            vicnames = [row[0] for row in csv.reader(vicfile) if row]
            vicfile.seek(0)
            vichouse = [row[1] for row in csv.reader(vicfile) if row]
            fname = [vicname.split(", ")[0] for vicname in vicnames[1:]]
            lname = [vicname.split(", ")[1] for vicname in vicnames[1:]]
            return fname, lname, vichouse

def spellcast():
   victim = sys.argv[1]
   effect = sys.argv[2]
   if spellcheck(victim, effect) == True:
        if "/" in victim:
            vicdir = list(victim.split("/"))
            vicreceipt = vicdir[-1]
        elif not "/" in victim:
            vicreceipt = victim
        if "/" in effect:
            efdir = list(effect.split("/"))
            efreceipt = efdir[-1]
        elif not "/" in effect:
            efreceipt = effect

        fname, lname, vichouse = spellmagic(victim, effect)
        
        with open(effect, "w", newline="") as effect:
            rower = csv.writer(effect)
            rower.writerow(["name", "surname", "house"])
            rower.writerows((zip(fname[1:], lname[1:], vichouse[1:])))

        print(f"\nScourgified {vicreceipt} --> {efreceipt}\n")

if __name__ == "__main__":
    spellcast()