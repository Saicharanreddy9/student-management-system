students = {}

def add_student():
    roll = input("Enter roll number: ")
    name = input("Enter student name: ")
    students[roll] = name
    print("Student added successfully")

def view_students():
    if not students:
        print("No records found")
    else:
        for roll, name in students.items():
            print(f"Roll: {roll}, Name: {name}")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
