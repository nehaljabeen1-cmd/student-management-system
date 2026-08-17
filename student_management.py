students = []
# ---------------- Load Data ---------------- #
def load_data():
    try:
        file = open("students.txt", "r")
        for line in file:
            data = line.strip().split(",")
            student = {
                "id": data[0],
                "name": data[1],
                "age": data[2] }
            students.append(student)
        file.close()
    except FileNotFoundError:
        pass
# ---------------- Save Data ---------------- #
def save_data():
    file = open("students.txt", "w")
    for student in students:
        file.write(student["id"] + "," +
                   student["name"] + "," +
                   student["age"] + "\n")
    file.close()
# ---------------- Add Student ---------------- #
def add_student():
    print("\n----- Add Student -----")
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    while True:
        try:
            age = int(input("Enter Student Age: "))
            break
        except ValueError:
            print("Please enter numbers only!")
    student = {
        "id": sid,
        "name": name,
        "age": str(age)}
    students.append(student)
    save_data()
    print("Student Added Successfully!")
# ---------------- Display Students ---------------- #
def display_students():
    if len(students) == 0:
        print("\nNo Student Record Found!")
        return
    print("\n------ Student Records ------")
    for student in students:
        print("------------------------")
        print("ID   :", student["id"])
        print("Name :", student["name"])
        print("Age  :", student["age"])
# ---------------- Search Student ---------------- #
def search_student():
    sid = input("Enter Student ID: ")
    for student in students:
        if student["id"] == sid:
            print("\nStudent Found!")
            print("ID   :", student["id"])
            print("Name :", student["name"])
            print("Age  :", student["age"])
            return
    print("Student Not Found!")
# ---------------- Update Student ---------------- #
def update_student():
    sid = input("Enter Student ID: ")
    for student in students:
        if student["id"] == sid:
            student["name"] = input("Enter New Name: ")
            while True:
                try:
                    age = int(input("Enter New Age: "))
                    student["age"] = str(age)
                    break
                except ValueError:
                    print("Invalid Age!")
            save_data()
            print("Student Updated Successfully!")
            return
    print("Student Not Found!")
# ---------------- Delete Student ---------------- #
def delete_student():
    sid = input("Enter Student ID: ")
    for student in students:
        if student["id"] == sid:
            students.remove(student)
            save_data()
            print("Student Deleted Successfully!")
            return
    print("Student Not Found!")
# ---------------- Menu ---------------- #
def menu():
    load_data()
    while True:
        print("\n====== Student Management System ======")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter Your Choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Thank You For Using The System!")
            break
        else:
            print("Invalid Choice!")
menu()