laptop_info = {
    "Brand": "hp",
    "Model": "hp omnibook x 14",
    "Ram": 16,
    "Storage": "1 TB",
    "Processor": "Snapdragon x elite"
}

# Prints laptop_info
# Prints values
# Updates ram values and adds new key and values
# Removes storage values
# makes a copy of the laptop_info
# Prints updated laptop_info 
# Prints orignal copy of the laptop_info 

laptop_info_copy = laptop_info.copy()

print("Laptop info",laptop_info)
print("values",laptop_info.values())
laptop_info.update({"Ram": 32, "Price": 80490})
laptop_info.pop("Storage")


print("updated info", laptop_info)
print("copy of the dictionary", laptop_info_copy )