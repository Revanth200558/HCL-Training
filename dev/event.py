# Event Registration System using Set and match-case
event1 = set()
event2 = set()
while True:
    print("\n--- Event Registration Menu ---")
    print("1. Register student in Event 1")
    print("2. Register student in Event 2")
    print("3. Show total participants")
    print("4. Show common participants")
    print("5. Cancel registration (from both events)")
    print("6. Remove student from Event 1")
    print("7. Remove student from Event 2")
    print("8. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            sid = input("Enter Student ID for Event 1: ")
            event1.add(sid)
            print("Student registered in Event 1.")
        case 2:
            sid = input("Enter Student ID for Event 2: ")
            event2.add(sid)
            print("Student registered in Event 2.")
        case 3:
            print("\nEvent 1 Participants:", event1)
            print("Total in Event 1:", len(event1))
            print("\nEvent 2 Participants:", event2)
            print("Total in Event 2:", len(event2))
        case 4:
            common = event1.intersection(event2)
            print("Common participants:", common)
        case 5:
            sid = input("Enter Student ID to cancel from both events: ")
            removed = False
            if sid in event1:
                event1.remove(sid)
                print("Removed from Event 1.")
                removed = True
            if sid in event2:
                event2.remove(sid)
                print("Removed from Event 2.")
                removed = True
            if not removed:
                print("Student ID not found in any event.")
        case 6:
            sid = input("Enter Student ID to remove from Event 1: ")
            if sid in event1:
                event1.remove(sid)
                print("Student removed from Event 1.")
            else:
                print("Student not found in Event 1.")
        case 7:
            sid = input("Enter Student ID to remove from Event 2: ")
            if sid in event2:
                event2.remove(sid)
                print("Student removed from Event 2.")
            else:
                print("Student not found in Event 2.")
        case 8:
            print("Exiting program.")
            break
        case _:
            print("Invalid choice. Try again.")
