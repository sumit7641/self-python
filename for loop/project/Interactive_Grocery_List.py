groceries = []
while True:
    items = input("Enter a grocery item (or type 'done'): ").strip().lower()
    if items == "done":
        break
    groceries.append(items)
    print(items)
    print(groceries)
# woek on it next day