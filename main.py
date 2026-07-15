from student import Student

students = []

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Show Topper")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    # Add Student
    if choice == 1:

        roll = int(input("Enter Roll Number: "))

        duplicate = False

        for student in students:
            if student.roll_no == roll:
                duplicate = True
                break

        if duplicate:
            print("Roll Number already exists.")
            continue

        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Invalid Marks")
            continue

        student = Student(roll, name, marks)
        students.append(student)

        print("Student Added Successfully")

    # View Students
    elif choice == 2:

        if len(students) == 0:
            print("No Students Found")

        else:
            print("\n===== Student List =====")

            for student in students:
                student.display()

    # Search Student
    elif choice == 3:

        roll = int(input("Enter Roll Number to Search: "))

        found = False

        for student in students:

            if student.roll_no == roll:
                print("\nStudent Found")
                student.display()
                found = True
                break

        if not found:
            print("Student Not Found")

    # Update Marks
    elif choice == 4:

        roll = int(input("Enter Roll Number to Update: "))

        found = False

        for student in students:

            if student.roll_no == roll:

                marks = float(input("Enter New Marks: "))

                if marks < 0 or marks > 100:
                    print("Invalid Marks")
                    break

                student.marks = marks
                print("Marks Updated Successfully")
                found = True
                break

        if not found:
            print("Student Not Found")

    # Delete Student
    elif choice == 5:

        roll = int(input("Enter Roll Number to Delete: "))

        found = False

        for student in students:

            if student.roll_no == roll:
                students.remove(student)
                print("Student Deleted Successfully")
                found = True
                break

        if not found:
            print("Student Not Found")

    # Show Topper
    elif choice == 6:

        if len(students) == 0:
            print("No Students Available")

        else:

            topper = students[0]

            for student in students:
                if student.marks > topper.marks:
                    topper = student

            print("\n===== Topper Details =====")
            topper.display()

    # Exit
    elif choice == 7:
        print("Thank You")
        break

    else:
        print("Invalid Choice")