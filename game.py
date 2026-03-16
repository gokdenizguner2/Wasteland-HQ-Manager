inventory = {"junk": 20, "cable": 10, "circuit": 2, "laser core": 0}

scheme = {"laser rifle": {"cable": 5, "circuit": 1, "laser core": 1},
          "laser pistol": {"cable": 3, "circuit": 1, "laser core": 1},
          "stealth suit": {"cable": 2, "circuit": 2, "laser core": 0}}

transaction_history = []


def show_inventory():
    for item, quantity in inventory.items():
        sorted_inventory = sorted(
            inventory.items(), key=lambda item: item[1], reverse=True)
    for item, quantity in sorted_inventory:
        print(f"{item}: {quantity}")


def craft_item():
    item_to_craft = input(
        "What would you like to craft? (laser rifle, laser pistol, stealth suit)\n> ").lower()
    if item_to_craft in scheme:
        required_materials = scheme[item_to_craft]
        can_craft = True
        for material, quantity in required_materials.items():
            if inventory.get(material, 0) < quantity:
                can_craft = False
                print(f"Not enough {material} to craft {item_to_craft}.")
                break
        if can_craft:
            for material, quantity in required_materials.items():
                inventory[material] -= quantity
            transaction_history.append(f"Crafted {item_to_craft}")
            print(f"{item_to_craft} crafted successfully!")
    else:
        print(
            "Invali item. Please choose from laser rifle, laser pistol, or stealth suit.")


def show_transaction_history():
    if transaction_history:
        sorted_history = sorted(
            transaction_history, key=lambda x: x.split()[1], reverse=True)
        for transaction in sorted_history:
            print(transaction)
    else:
        print("No transactions yet.")


while True:
    command = input("Welcome to HQ manager! Please enter your command\n"
                    "[1] See the inventory\n"
                    "[2] Craft at the workbench\n"
                    "[3] See the transaction history\n"
                    "[4] Exit\n> ")

    if command == "1":
        show_inventory()
    elif command == "2":
        craft_item()
    elif command == "3":
        show_transaction_history()
    elif command == "4":
        print("Exiting the system. Goodbye!")
        break
    else:
        print("Invalid command. Please try again.")
