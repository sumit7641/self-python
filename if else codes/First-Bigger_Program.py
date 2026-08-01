name = (input("Enter your name: ")).strip().title()
age = int(input("Enter your age: "))
marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks.")
else:
    print("Name",name)
    print("Age",age)
    print("Marks",marks)
    if marks >= 90:
        print("Grade A")
        scholarship = input("Do you want to apply for a scholarship? (yes/no):").lower()
        if scholarship == "yes":
            print("Application Submitted.")
        elif scholarship == "no":
            print("Maybe next time.")
        else:
            print("Wrong input try again")
    elif marks >= 80:
        print("Grade B")
        print("Scholarship not available.")
    elif marks >= 70:
        print("Grade C")
        print("Scholarship not available.")
    elif marks >= 60:
        print("Grade D")
        print("Scholarship not available.")
    else :
        print("Fail")