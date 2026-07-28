student = {}

while True:

    print("\n===== STUDENT RESULT MANAGER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Search Student")
    print("7. Total Students")
    print("8. Highest Marks")
    print("9. Lowest Marks")
    print("10. Average Marks")
    print("11. Pass / Fail Statistics")
    print("12. Show Grades")
    print("13. Sort Students By Marks")
    print("14. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:

        name = input("Enter Student Name: ")

        if name in student:
            print("Student Already Exists")
        else:
            marks = int(input("Enter Marks: "))

            if marks >= 0 and marks <= 100:
                student[name] = marks
                print("Student Added Successfully")
            else:
                print("Invalid Marks")

    elif choice == 2:

        if not student:
            print("No Student Found")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    elif choice == 3:

        name = input("Enter Student Name: ")

        if name not in student:
            print("Student Not Found")
        else:
            marks = student[name]

            if marks >= 35:
                print("Result : PASS")
            else:
                print("Result : FAIL")

    elif choice == 4:

        name = input("Enter Student Name: ")

        if name not in student:
            print("Student Not Found")
        else:
            marks = int(input("Enter New Marks: "))
            student[name] = marks
            print("Marks Updated Successfully")

    elif choice == 5:

        name = input("Enter Student Name: ")

        if name in student:
            student.pop(name)
            print("Student Deleted Successfully")
        else:
            print("Student Not Found")

    elif choice == 6:

        name = input("Enter Student Name: ")

        if name in student:
            print("Name :", name)
            print("Marks :", student[name])
        else:
            print("Student Not Found")

    elif choice == 7:

        print("Total Students :", len(student))

    elif choice == 8:

        if not student:
            print("No Student Found")
        else:
            top = max(student, key=student.get)
            print("Top Student :", top)
            print("Marks :", student[top])

    elif choice == 9:

        if not student:
            print("No Student Found")
        else:
            low = min(student, key=student.get)
            print("Lowest Student :", low)
            print("Marks :", student[low])

    elif choice == 10:

        if not student:
            print("No Student Found")
        else:
            avg = sum(student.values()) / len(student)
            print("Average Marks :", avg)

    elif choice == 11:

        if not student:
            print("No Student Found")
        else:
            passed = 0
            failed = 0

            for marks in student.values():

                if marks >= 35:
                    passed = passed + 1
                else:
                    failed = failed + 1

            percentage = (passed * 100) / len(student)

            print("Passed Students :", passed)
            print("Failed Students :", failed)
            print("Pass Percentage :", percentage)

    elif choice == 12:

        if not student:
            print("No Student Found")
        else:

            for name, marks in student.items():

                if marks >= 90:
                    grade = "A+"
                elif marks >= 80:
                    grade = "A"
                elif marks >= 70:
                    grade = "B"
                elif marks >= 60:
                    grade = "C"
                elif marks >= 35:
                    grade = "D"
                else:
                    grade = "F"

                print(name, ":", marks, ":", grade)

    elif choice == 13:

        if not student:
            print("No Student Found")
        else:
            data = sorted(student.items(), key=lambda x: x[1], reverse=True)

            for name, marks in data:
                print(name, ":", marks)

    elif choice == 14:

        print("Thank You")
        break

    else:
        print("Invalid Choice")