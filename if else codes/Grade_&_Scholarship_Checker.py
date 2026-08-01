marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks.")
elif marks >= 90:
    print("A")
    attendance = int(input("Attendance (%): "))
    if attendance >= 90:
        print("Scholarship Awarded!")
    else:
        print("Good marks, but attendance is too low.")   
elif marks >= 80:
    print("B")
elif marks >= 70:
    print("C")
elif marks >= 60:
    print("D")
else:
    print("Fail")
