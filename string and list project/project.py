# The original list
# Total number of students
# First student's name
# Last student's name
# All names in uppercase
# All names in lowercase
# The names sorted alphabetically
# The names in reverse order
# Ask the user for a name and print how many times it appears
# Ask the user for a name and print its index
# Add one new student to the list
# Remove one student from the list
# Print the final list


names = input("Enter 5 student names in one line, separated by commas: ").lower()
lists = names.split(",")
copy_names = names.split(",")

print("List of names =", lists)
print("Numbers of students =", len(lists))
print("First student's name =", lists[0])
print("Last student's name =", lists[-1])

upper = names.upper()
print("Names list in uppercase =", upper.split(","))

lower = names.lower()
print("Names in lowercase =", lower.split(","))

lists.sort()
print("sorted list =", lists)

lists.reverse()
print("reversed list =", lists)

name_finder = input("Enter a name to find out how many times it appeared: ").lower()
print("Your name appeared", lists.count(name_finder), "time")

index_finder = input("Enter a name to find it'd index: ").lower()

print("Name is on index", copy_names.index(index_finder))

new_student = input("Enter new student's name to add: ").lower()
copy_names.append(new_student)
print("New student added to the list =", copy_names)

remove_student = input("Enter a student's name to remove from list: ").lower()
copy_names.remove(remove_student)
print("A student have been removed fromn list =",copy_names)