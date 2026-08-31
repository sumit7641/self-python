students = [{"Name": "sumit", "Age": 20, "Marks": 90, "Grade": "A"},
            {"Name": "raj", "Age": 20, "Marks": 80, "Grade": "B"}
]
student_list = {}
marks = []
print("Total Students: ",len(students))
for student in students:
    student_list.update(student)
    marks.append(student_list["Marks"])
    print(type(marks))
print(marks)
print(max(marks))
print("Average marks: ",sum(marks)/len(marks))
for student in students:
    for key_data, Value_data in student.items():
        print(key_data, ":", Value_data)