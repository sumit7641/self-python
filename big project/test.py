students = []
student = {
    "Name": "Sumit",
    "age": 23,
    "marks": 89
}
hmm = {
    "Name": "kuro",
    "age": 25,
    "marks": 90
}
stu = {
    "Name": "rohan",
    "age": 26,
    "marks": 76
}


students.append(student)
students.append(hmm)
students.append(stu)

print(students)
for name in students:
    if name["Name"] == "Sumit":
        print("yes")
        students.remove(name)
print(students)
# print(students)
