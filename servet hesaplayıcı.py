def main():
    actions = []
    while True:
        choice = input(
            "Welcome to the system! Please choose an action: \n1. Start program ('start')\n2. Exit ('exit')\n> ").lower().strip()
        if choice == "exit":
            print("Exiting the program...")
            exit()
        elif choice == "start":
            settings = (0.01, 210, 60)
            print(
                f"System Ready! Precision: {settings[0]}, Nozzle: {settings[1]}°C, Bed: {settings[2]}°C")
            while True:
                action = input(
                    "-----\nPlease choose an action: \n1. Add to list ('add')\n2. Remove last item ('remove')\n3. Show list ('show')\n4. Exit ('exit')\n> ").lower().strip()
                if action == "add":
                    new_item = input("Enter the object you want to add: ")
                    actions.append(new_item)
                elif action == "remove":
                    if actions:
                        actions.pop()
                    else:
                        print("The list is empty, no item to remove.")
                elif action == "show":
                    if actions:
                        print("List items: ")
                        for i, item in enumerate(actions, start=1):
                            print(f"{i}. {item}")
                    else:
                        print("The list is empty, no items to show.")
                elif action == "exit":
                    print("Exiting the program...")
                    break
                else:
                    print("Invalid choice, please try again.")
        else:
            print("Invalid choice, please try again.")


main()
