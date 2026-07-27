student = {}

while True:
    print("\n-----STUDENT MANAGER APP-----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Check Result")
    print("4. exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        name = input("Enter Student Name: ")
        marks = int(input("Enter Student Marks: "))
        student[name] = marks
        print("Student Added Successfully")
    
    elif choice == 2:
        if not student:
            print("No Student Found!")
        else: 
            for name,mark in student.items():
                print(name," : ",mark)
        
    elif choice == 3:
        name = input("Enter Student Name: ")

        if name not in student:
            print("Student Not Found")
        
        else: 
            marks = student[name]
    
            if marks > 35:
                print("PASS")
            else:
                print("FAIL")

    elif choice == 4:
        print("Exiting....")
        break
    
    else:
        print("In-valid Input")