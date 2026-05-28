#jasmin
#todo

print("Welcome to your shopping list!")

shopping = []
completed = []

while True:
    menu = input("""
    1. Add an item to the to-do list
    2. Mark an item as Done
    3. Remove an item or Clear the List
    4. Exit the program
    """)


    if menu == "1":
        add = input("What do you want to add?: ")
        shopping.append(add)
        print("Shopping list:", shopping)

    elif menu == "2":
        done = input("What do you want to mark as complete?: ")

        try:
            shopping.remove(done)
            completed.append(done)
            print("Completed list:", completed)
        except:
            print("Error. Item not found in list. Try Again.")

    elif menu == "3":
        empty = input("Which list do you want to clear? (shopping, completed): ")
        print(empty, "list:")
        empty = []
        print(empty)


    elif menu == "4":
        break


    else:
            print("Sorry, input cannot be read. Please input 1, 2, 3, or 4.")
