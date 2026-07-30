phone_Book = {
    "John" : 9876543210,
    "Alice" : 8765432109,
    "Bob" : 7654321098,
    "David" : 6543210987
}

print("Phone book",phone_Book)
print("keys", phone_Book.keys())
print("values", phone_Book.values())

name_info_1 = input("Enter the name: ").lower().title()

print(name_info_1, phone_Book[name_info_1])

name_info_2 = input("Enter the second name: ").lower().title()

print(name_info_2, phone_Book.get(name_info_2) )
