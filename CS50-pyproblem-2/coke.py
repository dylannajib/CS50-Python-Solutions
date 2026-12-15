def clear():
    print("\033c",end="")

clear()
amount_due = 50
print("\033[3mIn a world where the currency is made up of only 25c, 10c and 5c coins ...\033[0m\n")
payment = input(f"You see a vending machine with a can of coke. You're craving for some coke.\n\nAmount due: {amount_due}c\n\nInsert coin: ")
payment = payment.replace("cents", "").replace("cent", "").replace("c", "")
coins = [25, 10, 5]

while True:
    try:
        payment = int(payment)
        if payment not in coins:
            raise ValueError
        amount_due -= payment
        clear()
        print("\033[3mIn a world where the currency is made up of only 25c, 10c and 5c coins ...\033[0m\n")
        if amount_due <= 0:
            break
        payment = input(f"You inserted {payment}c.\n\nAmount due: {amount_due}c\n\nInsert coin: ")
        payment = payment.replace("cents", "").replace("cent", "").replace("c", "")
    except ValueError:
        clear()
        print("\033[3mIn a world where the currency is made up of only 25c, 10c and 5c coins ...\033[0m\n")
        payment = input(f'Would a "{payment}" coin exist? exactly, sybau\n\nAmount due: {amount_due}c\n\nInsert coin: ')
        payment = payment.replace("cents", "").replace("cent", "").replace("c", "")

change = -1 * amount_due
clear()
print("\033[3mIn a world where the currency is made up of only 25c, 10c and 5c coins ...\033[0m\n")
print("You got your coke! But unfortunately the vending machine was an undercover cop.\nIt hauled your ass to Alcatraz, where you lived happily ever after.")

if change > 0:
    print(f"\nPaid: {payment}c\n\nChange: {change}c\n")
elif change == 0:
    print(f"\nPaid: {payment}c\n")  