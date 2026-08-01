pin = int(input("Enter your pin: "))

if pin == 1234:
    print("Access Granted.")
    withdraw = (input("Withdraw money? (yes/no): "))
    if withdraw == "yes":
        print("Processing...")
    else:
        print("Thank you for visiting.")
else:
    print("Access Denied")
    