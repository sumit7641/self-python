def get_student(name,marks):
    student = {
        "Name": name,
        "Marks": marks
    }
    return student

def is_passed(student):
    return student["Marks"] >= 50



student = get_student(input("Enter student name: "),int(input("Enter marks: ")))
passed = is_passed(student)
if passed:
     student.update({"Result": "Pass"})
else:
     student.update({"Result": "Fail"})

for  k_info, v_info in student.items():
        print(k_info,":",v_info)