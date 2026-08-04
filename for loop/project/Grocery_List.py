groceries = ["Milk", "Bread", "Eggs", "Rice", "Apple"]

print("My Grocery List")
number = 0
for item in groceries:
    number += 1
    print("Item number",number,item)
    if item.startswith("A"):
            print(item,"Starts with A!")
print("Total items: ",len(groceries))