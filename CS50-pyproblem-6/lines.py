import os, sys

def pylines():
    count = 0

    try:
        if len(sys.argv) != 2:
            raise ValueError
        exofile = sys.argv[1]
        if not os.path.isfile(exofile):
            raise FileNotFoundError
        if not exofile.endswith(".py"):
            raise ValueError
    except ValueError:
        if len(sys.argv) > 2:
            sys.exit("[ERR: Too many command-line arguments]")
        elif len(sys.argv) < 1:
            sys.exit("[ERR: Too few command-line arguments]")
        elif not exofile.endswith(".py"):
            sys.exit("[ERR: Only works with .py]")
        else:
            sys.exit("[ERR: Invalid command-line argument]")
    except FileNotFoundError:
        sys.exit("[ERR: File/directory does not exist]")

    if "/" in exofile:
        directory = list(exofile.split("/"))
        filename = directory[-1]
    elif not "/" in exofile:
        filename = exofile

    with open(exofile) as endofile:
        for line in endofile:
            if line.strip() and not line.strip().startswith("#"):
                count += 1
        print(f"\n{filename} has {count} lines\n")
    
if __name__ == "__main__":
    pylines()