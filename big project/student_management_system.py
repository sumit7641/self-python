# this is out side of while loop so it can store values even after loop ends
students = []
grade_a = []
grade_b = []
grade_c = []
grade_d = []
grade_f = []
#================================================================================================================================
#loop for main menu
while True:
    # main menu
    print()
    print("========== Student management system ==========")
    print()
    command = input("Enter the command or (command! for lists of commands): ").strip().lower()
#================================================================================================================================
    # if command is add student 
    if command == "add student":
#--------------------------------------------------------------------------------------------------------------------------------
        # add student menu
        while True:
            # first loop for student_name
            student_data = {}
            print()
            print("========== Add student list ==========")
            print()
            student_name = input("Enter student student_name: ").strip().title()
            student_data.update({"Name": student_name})
            # second loop for Student's age if it's wrong
            while True:
                student_age = int(input("Enter student_age: "))
                # if Student's age is less then 18
#.................................................................................................................................
                if student_age < 18:
                    print("Student's age is below 18 try again")
                    # if Student's age is grater then 18
                elif student_age >= 18:
                    student_data.update({"Age": student_age})
                    # third loop for Student's marks if it's wrong  
                    while True:
                        student_marks = int(input("Enter student_marks: "))
                        # if student_marks is less then 0
                        if student_marks < 0:
                            print("Must be between 0 and 100 try again")
                        # if Student's marks are grater then 100
                        elif student_marks >100:
                            print("it's above 100 must be between 0 and 100 try again")
                        # if Student's marks is between 0 to 100
                        else:
                            # for grade A
                            student_data.update({"Marks": student_marks})
                            if student_marks>=90:
                                grade = "A"
                                student_data.update({"grade":grade})
                                students.append(student_data)
                                grade_a.append(student_data)
                                print()
                                print("---------------Submission successful---------------")
                                print()
                                # breaks student_marks loop here
                                break
                            elif student_marks>=80:
                                # fore grade B
                                grade = "B"
                                student_data.update({"grade":grade})
                                students.append(student_data)
                                grade_b.append(student_data)
                                print()
                                print("---------------Submission successful---------------")
                                print()
                                # breaks student_marks loop here
                                break
                            elif student_marks>=70:
                                # for grade C
                                grade = "C"
                                student_data.update({"grade":grade})
                                students.append(student_data)
                                grade_c.append(student_data)
                                print()
                                print("---------------Submission successful---------------")
                                print()
                                # breaks student_marks loop here
                                break
                            elif student_marks>=60:
                                # for grade D
                                grade = "D"
                                student_data.update({"grade":grade})
                                students.append(student_data)
                                grade_d.append(student_data)
                                print()
                                print("---------------Submission successful---------------")
                                print()
                                # breaks student_marks loop here
                                break
                            else:
                                # for Fail
                                grade = "Fail"
                                student_data.update({"grade":grade})
                                students.append(student_data)
                                grade_f.append(student_data)
                                print()
                                print("---------------Submission successful---------------")
                                print()
                                # breaks student_marks loop here
                                break
                    # breaks student_age loop here
                    break
#..............................................................................................................................
            while True:
                command = input("(exit) for exiting if you want to retun to main then enter (main) or (new) for adding new student: ").strip().lower()
#..............................................................................................................................
                if command == "main":
                    break
                elif command == "new":
                    # this let's the add student loop run again
                    break
                elif command =="exit":
                    # braks student_name loop
                    break
                else:
                    print()
                    print("no command found (new),(main),(ext)")
                    print()
                    pass
#.............................................................................................................................
            if command == "main":
                # braks student_name loop
                break
#.............................................................................................................................
    if command =="exit":
        print()
        print("Thank you!")
        print()
        # breaks the hole programe after add student is complete and use types exit if wanted not needed but i added
        break
#=============================================================================================================================
# this part is for view student command
    elif command == "view students":
        print()
        print("========== View students list ==========")
        print()
        if students == []:
            print("no students here!")
        else:
            for count, student in enumerate(students, start=1):
                print()
                print(count,".")
                print()
                for key_data, value_data in student.items():
                    print(key_data, ":", value_data)
                print()
                print("---------------------------------------------")
#=============================================================================================================================
# GOT BOARED FROM HERE SO NO MOEW COMMENTS :)
    elif command == "search student":
        while True:
            print()
            print("========== Search student list ==========")
            print()
            check = 0
            search = input("Enter student name to search: ").strip().title()
#.............................................................................................................................             
            for student in students:
                if student["Name"] == search:
                    print()
                    print("---------------Student found-----------------")
                    print()
                    for key_data, value_data in student.items():
                        print(key_data, ":", value_data)
                        check += 1
                    print("---------------------------------------------")
#.............................................................................................................................             
            if students == []:
                print("no student found!")
            elif check == 0:
                print("no student found!")
            while True:
                command = input("(exit) for exiting if you want to retun to main then enter (main) or (new) to search new student: ").strip().lower()
#.............................................................................................................................             
                if command == "new":
                    break
                elif command == "main":
                    break
                elif command == "exit":
                    break
                else:
                    print("Wrong command try again")
#.............................................................................................................................             
            if command == "main":
                break
            elif command == "exit":
                break
#.............................................................................................................................             
    if command == "exit":
        print("Thank you!")
        break    
#.............................................................................................................................             
#=============================================================================================================================
    elif command == "delete student":
        print()
        print("========== Delete student list ==========")
        print()
        count = 0
        delete_student = input("Enter student's name to delete it from list: ").strip().title()
#.............................................................................................................................
        for student in students:
            if student["Name"] == delete_student:
                count += 1
                students.remove(student)
        for student in grade_a:
            if student["Name"] == delete_student:
                grade_a.remove(student)
        for student in grade_b:
            if student["Name"] == delete_student:
                grade_b.remove(student)
        for student in grade_c:
            if student["Name"] == delete_student:
                grade_c.remove(student)
        for student in grade_d:
            if student["Name"] == delete_student:
                grade_d.remove(student)
        for student in grade_f:
            if student["Name"] == delete_student:
                grade_f.remove(student)
        if count != 0:
            print()
            print("---------------Student deleted successful---------------")
            print()
        if count == 0:
            print()
            print("---------------Student not found!---------------")
            print()
#.............................................................................................................................
#=============================================================================================================================
    elif command == "statistics":
        student_list = {}
        marks = []
#.............................................................................................................................
        if students != []:
            print()
            print("--------------- statistics ---------------")
            print()
            print("Total Students: ",len(students))
            for student in students:
                student_list.update(student)
                marks.append(student_list["Marks"])
            print()
            print("---------------------------------------------")
            print()
            print("Highest marks: ",max(marks))
            print("Lowest marks: ",min(marks))
            print("Average marks: ",sum(marks)/len(marks))
            print()
            print("---------------------------------------------")
            print()
            print("--------------- Grade A students ---------------")
#.............................................................................................................................
            if grade_a == []:
                print()
                print("No students in grade A yet")
                print()
            for count,student in enumerate(grade_a, start=1):
                print()
                print(count,".")
                print()
                for key_data, value_data in student.items():
                    print(key_data, ":", value_data)
                print()
                print("---------------------------------------------")
            print("--------------- Grade B students ---------------")
            if grade_b == []:
                print()
                print("No students in grade B yet")
                print()
            for count,student in enumerate(grade_b, start=1):
                print()
                print(count,".")
                print()
                for key_data, value_data in student.items():
                    print(key_data, ":", value_data)
                print()
                print("---------------------------------------------")
            print("--------------- Grade C students ---------------")
            if grade_c == []:
                print()
                print("No students in grade C yet")
                print()
            for count,student in enumerate(grade_c, start=1):
                print()
                print(count,".")
                print()
                for key_data, value_data in student.items():
                    print(key_data, ":", value_data)
                print()
                print("---------------------------------------------")
            print("--------------- Grade D students ---------------")
            if grade_d == []:
                print()
                print("No students in grade D yet")
                print()
            for count,student in enumerate(grade_d, start=1):
                print()
                print(count,".")
                print()
                for key_data, value_data in student.items():
                    print(key_data, ":", value_data)
                print()
                print("---------------------------------------------")
            print("--------------- Failed  students ---------------")
            if grade_f == []:
                print()
                print("No students Failed yet")
                print()
            for count,student in enumerate(grade_f, start=1):
                print()
                print(count,".")
                print()
                for key_data, value_data in student.items():
                    print(key_data, ":", value_data)
                print()
                print("---------------------------------------------")
#.............................................................................................................................
        else:
            print("---------------Student's not found!---------------")
#.............................................................................................................................
#=============================================================================================================================
 # if command is command!
    elif command == "command!":
        lists = ["add student","view students","search student","delete student","statistics","exit"]
        print("---------------Commands list---------------")
        for commd, number in enumerate(lists, start=1):
            print(commd,number)
#=============================================================================================================================
    elif command == "exit":
        print("Thank you")
        break
#=============================================================================================================================