import os, sys, csv
from tabulate import tabulate

def pizza_check(exofile):
    try:
        if len(sys.argv) != 2:
            raise ValueError
        if not os.path.isfile(exofile):
            raise FileNotFoundError
        if not exofile.endswith(".csv"):
            raise ValueError
        return True
    except ValueError:
        if len(sys.argv) > 2:
            sys.exit("[ERR: Too many command-line arguments]")
        elif len(sys.argv) < 2:
            sys.exit("[ERR: Too few command-line arguments]")
        elif not exofile.endswith(".csv"):
            sys.exit("[ERR: Only works with .csv]")
        else:
            sys.exit("[ERR: Invalid command-line argument]")
    except FileNotFoundError:
        sys.exit("[ERR: File/directory does not exist]")
        
def pizza_box(exofile):
    if pizza_check(exofile) == True:
        with open(exofile) as endofile:
            pizzas = list(csv.reader(endofile))
            pizza_boxed = tabulate(pizzas, tablefmt="grid")
            return pizza_boxed

def pizza_main():
    exofile = sys.argv[1]
    if pizza_check(exofile) == True:
        if "/" in exofile:
            directory = list(exofile.split("/"))
            filename = directory[-1]
        elif not "/" in exofile:
            filename = exofile
        pizza_boxed = pizza_box(exofile)
        print(f"\nHere's your {filename} menu, twin\n\n{pizza_boxed}\n")

if __name__ == "__main__":
    pizza_main()