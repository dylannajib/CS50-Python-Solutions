from collections import Counter

def clear():
    print("\033c", end="")
clear()

menu = {
    "bajataco": 4.25,
    "burrito": 7.50,
    "bowl": 8.50,
    "nachos": 11.00,
    "quesadilla": 8.50,
    "superburrito": 8.50,
    "superquesadilla": 9.50,
    "taco": 3.00,
    "tortillasalad": 8.00
}

menu_name = {
    "bajataco": "Baja Taco",
    "burrito": "Burrito",
    "bowl": "Bowl",
    "nachos": "Nachos",
    "quesadilla": "Quesadilla",
    "superburrito": "Super Burrito",
    "superquesadilla": "Super Quesadilla",
    "taco": "Taco",
    "tortillasalad": "Tortilla Salad"
}

correct_order = None
order_list = []
sum_price = 0
added_price = 0

print("Here's our menu ese\n")
while True:
    try:
        if correct_order != None:
            order_list.append(correct_order)
        counts = Counter(order_list)
        order = input(
            "Baja Taco ($4.25), Burrito ($7.50), Bowl ($8.50), Nachos ($11.00), Quesadilla ($8.50),\n"
            "Super Burrito ($8.50), Super Quesadilla ($9.50), Taco ($3.00), Tortilla Salad ($8.00)\n\n"
            f"Order list: {", ".join(f"{counts[order_list]}x {order_list}" for order_list in counts)}\n\nAdd order: "
        )
        order_check = order.lower().replace(" ", "").replace("_", "").replace("-", "").replace(".", "")
        if order_check not in menu:
            raise ValueError
        correct_order = menu_name[order_check]
        added_price = menu[order_check]
        sum_price =+ added_price
        clear()
        print("Anything else?\n")

    except ValueError:
        clear()
        correct_order = None
        print(f"Cabrone, ts do not exist\n")

    except EOFError:
        clear()
        print(
            "Ok pay here\n\nBaja Taco ($4.25), Burrito ($7.50), Bowl ($8.50), Nachos ($11.00), Quesadilla ($8.50),\n"
            "Super Burrito ($8.50), Super Quesadilla ($9.50), Taco ($3.00), Tortilla Salad ($8.00)\n\n"
            f"\033[3m+ {", ".join(f"{counts[order_list]}x {order_list}" for order_list in counts)} to inventory\033[0m\n\n"
            f"\033[3m- ${sum_price:.2f}\033[0m\n"
        )
        break
