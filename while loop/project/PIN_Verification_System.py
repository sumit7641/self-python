password = 0
while password != 1234:
    password = int(input("Enter your PIN:"))
    if password ==1234:
        print("Access Granted!")
        Withdraw = input("Withdraw money? (yes/no): ").strip().lower()
        if Withdraw == "yes":
                print(Withdraw)
                print("Processing...")
        elif Withdraw == "no":
             print(Withdraw)
             print("Thank you for visiting.")
    elif password != 1234:
        print("Wrong PIN. Try again.")