# Student CGPA Management System using Dictionary

students = {}
while True:
    print("\n--- Student Information Menu ---")
    print("1. Add new student")
    print("2. Update CGPA")
    print("3. Search student by roll number")
    print("4. Display all students")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            roll = input("Enter roll number: ")
            if roll in students:
                print("Student already exists.")
            else:
                name = input("Enter name: ")
                dept = input("Enter department: ")
                cgpa = float(input("Enter CGPA: "))
                students[roll] = {
                    "name": name,
                    "department": dept,
                    "cgpa": cgpa
                }
                print("Student added successfully.")
        case 2:
            roll = input("Enter roll number to update CGPA: ")
            if roll in students:
                new_cgpa = float(input("Enter new CGPA: "))
                students[roll]["cgpa"] = new_cgpa
                print("CGPA updated successfully.")
            else:
                print("Student not found.")

        case 3:
            roll = input("Enter roll number to search: ")
            if roll in students:
                print("Student Details:")
                print("Name:", students[roll]["name"])
                print("Department:", students[roll]["department"])
                print("CGPA:", students[roll]["cgpa"])
            else:
                print("Student not found.")

        case 4:
            if not students:
                print("No students found.")
            else:
                print("\nAll Students:")
                for roll, details in students.items():
                    print(f"Roll: {roll}")
                    print(f"  Name: {details['name']}")
                    print(f"  Department: {details['department']}")
                    print(f"  CGPA: {details['cgpa']}")
                    print("-" * 20)

        case 5:
            print("Exiting program.")
            break

        case _:
            print("Invalid choice. Try again.")
