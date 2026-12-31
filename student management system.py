
import json

students = []

def load_students():
    try:
        with open("students.json", "r") as file:
            students.extend(json.load(file))

    except (FileNotFoundError, json.JSONDecodeError):
        pass


def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    name = input("Enter student name: ")

    if name == "":
       print("Name cannot be empty!")
       return

    roll_no = input("Enter roll number: ")

    if roll_no == "":
       print("Roll number cannot be empty!")
       return
    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return
    course = input("Enter course: ")

    if course == "":
        print("Course cannot be empty!")
        return

    student = {
        "name": name,
        "roll_no": roll_no,
        "course": course
    }

    students.append(student)
    save_students()

    print("Student Name:", name)
    print("Roll Number:", roll_no)
    print("Course:", course)
    print("Student added successfully!")


def add_multiple_students():
    total = int(input("How many students do you want to add? "))

    for i in range(total):
        print(f"\nStudent {i + 1}")
        add_student()


def view_students():
    if len(students) == 0:
        print("No students found!")
    else:
        for student in students:
            print(student)


def search_student():
    search_roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll_no"] == search_roll:
            print("Student Found!")
            print(student)
            return

    print("Student not found!")


def update_student():
    search_roll = input("Enter roll number to update: ")

    for student in students:
        if student["roll_no"] == search_roll:
            print("Student Found!")
            field = input("What do you want to update? (name/course): ")

            if field == "name":
                new_value = input("Enter new name: ")
                student["name"] = new_value
                save_students()

            elif field == "course":
                new_value = input("Enter new course: ")
                student["course"] = new_value
                save_students()

            else:
                print("Invalid field!")
                return

            print("Student details updated successfully!")
            return

    print("Student not found!")


def delete_student():
    search_roll = input("Enter roll number to delete: ")

    for student in students:
        if student["roll_no"] == search_roll:
            print("Student Found!")
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found!")


load_students()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Add Multiple Students")
    print("4. Search Student")
    print("5. Update Student")
    print("6. Delete Student")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        add_multiple_students()

    elif choice == "4":
        search_student()

    elif choice == "5":
        update_student()

    elif choice == "6":
        delete_student()

    elif choice == "7":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
