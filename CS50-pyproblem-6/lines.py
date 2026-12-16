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
        else:
            sys.exit("[ERR: Invalid argument]")
    except FileNotFoundError:
        sys.exit("[ERR: file/directory doesn't exist]")

    if "/" in exofile:
        directory = list(exofile.split("/"))
        filename = directory[-1]

    with open(exofile) as endofile:
        for line in endofile:
            if line.strip():
                count += 1
        print(f"\n{filename} has {count} lines\n")
    
if __name__ == "__main__":
    pylines()