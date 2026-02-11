s = []
while True:
    print("\nSelect your choice:")
    print("1. Enter student details")
    print("2. Add mark")
    print("3. Remove student mark")
    print("4. Display class statistics")
    print("5. Sorted list of students based on total marks")
    print("6. Exit")
    c = int(input("Enter your choice: "))
    match c:
        case 1:
            name = input("Enter student name: ")
            roll_no = int(input("Enter roll number: "))
            s.append({'name': name, 'roll_no': roll_no, 'marks': []})
            print("Student details added successfully.")
        case 2:
            roll_no = int(input("Enter roll number: "))
            mark = float(input("Enter mark to add: "))
            for student in s:
                if student['roll_no'] == roll_no:
                    student['marks'].append(mark)
                    print("Mark added successfully.")
                    break
            else:
                print("Student not found.")
        case 3:
            roll_no = int(input("Enter roll number: "))
            mark = float(input("Enter mark to remove: "))
            for student in s:
                if student['roll_no'] == roll_no:
                    if mark in student['marks']:
                        student['marks'].remove(mark)
                        print("Mark removed successfully.")
                    else:
                        print("Mark not found.")
                    break
            else:
                print("Student not found.")
        case 4:
            if not s:
                print("No student records available.")
            else:
                totals = []
                for student in s:
                    total = sum(student['marks'])
                    totals.append((student, total))
                highest_student, highest_total = max(totals, key=lambda x: x[1])
                lowest_student, lowest_total = min(totals, key=lambda x: x[1])
                class_average = sum(t[1] for t in totals) / len(totals)
                print("\nClass Statistics")
                print("-" * 30)
                print(f"Highest Scorer: {highest_student['name']} (Roll No: {highest_student['roll_no']})")
                print(f"Total Marks: {highest_total}")
                print("-" * 30)
                print(f"Lowest Scorer: {lowest_student['name']} (Roll No: {lowest_student['roll_no']})")
                print(f"Total Marks: {lowest_total}")
                print("-" * 30)
                print(f"Class Average (Total Marks): {class_average:.2f}")
        case 5:
            sorted_students = sorted(
                s,
                key=lambda x: sum(x['marks']),
                reverse=True
            )
            print("\nStudents sorted by total marks:")
            for student in sorted_students:
                total = sum(student['marks'])
                print(f"Name: {student['name']}, Roll No: {student['roll_no']}, Total Marks: {total}")
        case 6:
            print("Exiting the program.")
            break
        case _:
            print("Invalid choice.")
