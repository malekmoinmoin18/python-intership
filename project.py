
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    course = input("Enter Course: ")
    marks1 = int(input("Enter Subject 1 Marks: "))
    marks2 = int(input("Enter Subject 2 Marks: "))
    marks3 = int(input("Enter Subject 3 Marks: "))

    total = marks1 + marks2 + marks3
    percentage = total / 3

    if percentage >= 35:
        result = "Pass"
    else:
        result = "Fail"

    file = open("students.txt", "a")
    file.write(f"{roll},{name},{course},{marks1},{marks2},{marks3},{total},{percentage:.2f},{result}\n")
    file.close()

    print("Student Added Successfully!")


def view_students():
    try:
        file = open("students.txt", "r")
        records = file.readlines()
        file.close()

        if len(records) == 0:
            print("No Student Records Found")
        else:
            for record in records:
                data = record.strip().split(",")

                print("\nRoll Number:", data[0])
                print("Name:", data[1])
                print("Course:", data[2])
                print("Subject 1:", data[3])
                print("Subject 2:", data[4])
                print("Subject 3:", data[5])
                print("Total:", data[6])
                print("Percentage:", data[7])
                print("Result:", data[8])

    except FileNotFoundError:
        print("No Student Records Found")


def search_student():
    roll = input("Enter Roll Number to Search: ")

    try:
        file = open("students.txt", "r")
        found = False

        for record in file:
            data = record.strip().split(",")

            if data[0] == roll:
                print("\nStudent Found")
                print("Name:", data[1])
                print("Course:", data[2])
                print("Total Marks:", data[6])
                print("Percentage:", data[7])
                print("Result:", data[8])
                found = True
                break

        file.close()

        if found == False:
            print("Student Not Found")

    except FileNotFoundError:
        print("No Student Records Found")


def update_student():
    roll = input("Enter Roll Number to Update: ")

    try:
        file = open("students.txt", "r")
        records = file.readlines()
        file.close()

        found = False

        for i in range(len(records)):
            data = records[i].strip().split(",")

            if data[0] == roll:
                name = input("Enter New Name: ")
                course = input("Enter New Course: ")
                marks1 = int(input("Enter Subject 1 Marks: "))
                marks2 = int(input("Enter Subject 2 Marks: "))
                marks3 = int(input("Enter Subject 3 Marks: "))

                total = marks1 + marks2 + marks3
                percentage = total / 3

                if percentage >= 35:
                    result = "Pass"
                else:
                    result = "Fail"

                records[i] = f"{roll},{name},{course},{marks1},{marks2},{marks3},{total},{percentage:.2f},{result}\n"

                found = True
                break

        if found:
            file = open("students.txt", "w")
            file.writelines(records)
            file.close()
            print("Student Updated Successfully!")
        else:
            print("Student Not Found")

    except FileNotFoundError:
        print("No Student Records Found")


def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    try:
        file = open("students.txt", "r")
        records = file.readlines()
        file.close()

        new_records = []
        found = False

        for record in records:
            data = record.strip().split(",")

            if data[0] == roll:
                found = True
            else:
                new_records.append(record)

        if found:
            file = open("students.txt", "w")
            file.writelines(new_records)
            file.close()
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found")

    except FileNotFoundError:
        print("No Student Records Found")


while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice! Please Try Again.")
