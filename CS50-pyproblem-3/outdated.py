def clear():
    print("\033c", end="")
clear()

def calendaroo():
    month_longer = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]
    month_list = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
    month_match = {
        "jan": "01", "feb": "02", "mar": "03", "apr": "04", "may": "05", "jun": "06", "jul": "07", "aug": "08", "sep": "09", "oct": "10",
        "nov": "11", "dec": "12"
    }
    return month_list, month_match, month_longer

def get_date():
    month_list, month_match, month_longer = calendaroo()
    import time

    while True:
        try:
            form = input("MM/DD/YYYY or DD/MM/YYYY?\n\n")
            form = form.upper()
            if not form == "MM/DD/YYYY" and not form == "DD/MM/YYYY":
                raise ValueError
            clear()
            break
        except ValueError:
            print("\n[ERR: Invalid Input]")
            time.sleep(2)
            clear()
            pass

    while True:
        print(f"MM/DD/YYYY or DD/MM/YYYY?\n\n{form}\n")
        date = input("Date: ")
        date = date.replace(",", "")

        if "/" in date:
            if form == ("MM/DD/YYYY"):
                m, d, y = date.split("/")
            elif form == ("DD/MM/YYYY"):
                d, m, y = date.split("/")
            try:
                d = int(d)
                m = int(m)
                y = int(y)
                break
            except ValueError:
                print("\n[ERR: Invalid Input]")
                time.sleep(2)
                clear()
                pass

        elif not "/" in date:
            if form == ("MM/DD/YYYY"):
                m, d, y = date.split(" ")
            elif form == ("DD/MM/YYYY"):
                d, m, y = date.split(" ")
            m = m.lower()

            try:
                if not m.isalpha():
                    raise ValueError
                if m in month_longer:
                    m = m[:3]
                if m not in month_list:
                    raise ValueError
                d = int(d)
                y = int(y)
                break
            except ValueError:
                print("\n[ERR: Invalid Input]")
                time.sleep(2)
                clear()
                pass
        
    return date, d, m, y, month_match

def date_converter_8601():
    date, d, m, y, month_match = get_date()
    if not "/" in date:
        m = month_match[m]
    returned_date = f"{str(y)}/{str(m)}/{str(d)}"
    print(f"\n(In ISO 8601): {returned_date}\n")
    return returned_date

if __name__ == "__main__":
    date_converter_8601()