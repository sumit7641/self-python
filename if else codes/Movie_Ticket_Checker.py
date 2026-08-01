age = int(input("Enter your age: "))
movie_ticket = input("Do you have a ticket? enter yes or no: ")

if age >= 18:
    if movie_ticket == "yes":
        print("Enjoy the movie!")
    else:
        print("Please buy a ticket.")
else:
    print("You are too young.")