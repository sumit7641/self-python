marks = int(input("Enter your marks: "))

if marks < 0:
    print("Invalid marks.")
elif marks > 100:
    print("Invalid marks.")
elif marks >= 90:
    print("A")
elif marks >= 80:
    print("B")
elif marks >= 70:
    print("C")
elif marks >= 60:
    print("D")
else:
    print("Fail.")