def clear():
    print("\033c", end="")

clear()

calorie_list = {
    "apple": 130, "avocado": 50, "banana": 110, "cantaloupe": 50, "grapefruit": 60, "grapes": 60,
    "honeydewmelon": 50, "kiwifruit": 90, "lemon": 15, "lime": 20, "nectarine": 60, "orange": 80,
    "peach": 60, "pear": 100, "pineapple": 50, "plums": 70, "strawberries": 50, "sweetcherries": 100,
    "tangerine": 50, "watermelon": 80
}

fruit = input("Fruitybot: Yass, what fruit do we want?\n\nYou: ")

while True:
    fruit_name = fruit
    fruit = fruit.lower().replace(" ", "").replace("_", "").replace("strawberry", "strawberries").replace("sweetcherry", "sweetcherries").replace("s", "")
    if not fruit.isalpha():
        clear()
        fruit = input(f'Fruitybot: Mf is there a fruit named "{fruit}"?? exactly, sybau\n\nYou: ')
    if not fruit in calorie_list:
        clear()
        fruit = input(f'Fruitybot: Gurll, sorry but we are like lacking "{fruit}" right now cus iz like, not the tea you know?\n\nYou: ')
    else:
        clear()
        print(f"Fruitybot: {fruit_name}, huh? motherr, that'll be {calorie_list[fruit]} calories, so it'll cost ${calorie_list[fruit]}!\n\nYou: Fuck you\n")
        break