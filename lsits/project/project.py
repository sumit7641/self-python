# Create a program that:

# Creates a list of numbers.
# Prints the total number of items.
# Prints the largest number.
# Prints the smallest number.
# Prints the sum of all numbers.
# Sorts the list.
# Reverses the list.
# Counts how many times a chosen number appears.
# Finds the index of a chosen number.

numbers = [2015, 2023, 2024, 2019, 2020, 2016, 2017, 2018,2021, 2022,  2025, 2026, 2017]

print(numbers)
print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

print(numbers.count(int(input("Enter the number to find: "))))
print(numbers.index(int(input("Enter the number to find it's index: "))))