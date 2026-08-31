
# Take the student's name and age as normal parameters.
# Take any number of subjects using *subjects.
# Take extra information such as city, grade, hobby, etc. using **details.
# Print everything in a clean format.

def student_info(name, age, *subjects, **details):
    print()
    print("===== Student Information =====")
    print("Nmae: ",name)
    print("Age: ",age)
    print()
    print("Subjects: ")
    for subject in subjects:
        print(subject)
    print()
    print("Additional Information: ")
    for key, value in details.items():
        print(key, ":", value)
    print(details)
student_info(input("Enter name: ").strip().lower(), int(input("Enter age: ")), input("Enter subject: ").strip().lower(),input("Enter subject: ").strip().lower(),input("Enter subject: ").strip().lower(), city=input("Enter city name: ").strip().lower(), hobby=input("Enter your hobby: ").strip().lower(), goal=input("Enter your goal: ").strip().lower())