students = []

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks: "))

    student = [roll, name, marks]
    students.append(student)

    print("Student Added Successfully!")

def display_students():
    for s in students:
        print("Roll No:", s[0])
        print("Name:", s[1])
        print("Marks:", s[2])

def search_student():
    roll = input("Enter Roll Number to Search: ")

    for s in students:
        if s[0] == roll:
            print("Student Found!")
            print("Name:", s[1])
            print("Marks:", s[2])
            return

    print("Student Not Found!")

def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    for s in students:
        if s[0] == roll:
            students.remove(s)
            print("Student Deleted!")
            return

    print("Student Not Found!")

def save_data():
    with open("students.txt", "w") as file:
        for s in students:
            file.write(",".join(map(str, s)) + "\n")

    print("Data Saved Successfully!")

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Save Data")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        save_data()
    elif choice == "6":
        break
    else:
        print("Invalid Choice!")