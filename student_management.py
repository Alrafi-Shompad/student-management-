import os

FILE_NAME = "students.txt"

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{roll},{name},{marks}\n")

    print("✅ Student added successfully!")

def view_students():
    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as file:
        students = file.readlines()

    if not students:
        print("No students available.")
        return

    print("\n--- Student List ---")
    for student in students:
        roll, name, marks = student.strip().split(",")
        print(f"Roll: {roll} | Name: {name} | Marks: {marks}")

def search_student():
    roll_search = input("Enter roll number to search: ")

    with open(FILE_NAME, "r") as file:
        for student in file:
            roll, name, marks = student.strip().split(",")
            if roll == roll_search:
                print(f"🎯 Found: Roll: {roll}, Name: {name}, Marks: {marks}")
                return

    print("❌ Student not found.")

def delete_student():
    roll_delete = input("Enter roll number to delete: ")
    found = False

    with open(FILE_NAME, "r") as file:
        students = file.readlines()

    with open(FILE_NAME, "w") as file:
        for student in students:
            roll, _, _ = student.strip().split(",")
            if roll != roll_delete:
                file.write(student)
            else:
                found = True

    if found:
        print("🗑 Student deleted successfully.")
    else:
        print("❌ Student not found.")

def main_menu():
    while True:
        print("""
===== Student Management System =====
1. Add Student
2. View Students
3. Search Student
4. Delete Student
5. Exit
""")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("👋 Exiting program.")
            break
        else:
            print("⚠ Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()
