while True:
    groceries = []
    while True:
        lists = input("Enter a grocery item (or type 'done'): ").strip().lower()
        if lists == "done":
            break
        groceries.append(lists)
    print("My Grocery List")
    count = 0
    for item in groceries:
        count += 1
        print("item", count, item)
    print("Total items: ",len(groceries))
    while True:
        choice = input("For new list enter new or exit! to exit: ").strip().lower()
        if choice == "new":
            break
        elif choice == "exit!":
            break
        else:
            print("only (yes or exit!) try again!")
            pass
    if choice == "exit!":
         break