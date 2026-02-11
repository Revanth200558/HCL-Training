# Email Subscription Manager using Set and match-case

newsletter_A = set()
newsletter_B = set()
def is_valid_gmail(email):
    return email.endswith("@gmail.com")
while True:
    print("\n--- Email Subscription Menu ---")
    print("1. Add subscriber to Newsletter A")
    print("2. Add subscriber to Newsletter B")
    print("3. Remove subscriber from Newsletter A")
    print("4. Remove subscriber from Newsletter B")
    print("5. Show all subscribers")
    print("6. Show common subscribers (A & B)")
    print("7. Exit")
    choice = int(input("Enter your choice: "))
    match choice:
        case 1:
            email = input("Enter email to add to Newsletter A: ")
            if is_valid_gmail(email):
                newsletter_A.add(email)
                print("Subscriber added to Newsletter A.")
            else:
                print("Invalid email. Must end with @gmail.com")
        case 2:
            email = input("Enter email to add to Newsletter B: ")
            if is_valid_gmail(email):
                newsletter_B.add(email)
                print("Subscriber added to Newsletter B.")
            else:
                print("Invalid email. Must end with @gmail.com")
        case 3:
            email = input("Enter email to remove from Newsletter A: ")
            if email in newsletter_A:
                newsletter_A.remove(email)
                print("Subscriber removed from Newsletter A.")
            else:
                print("Email not found in Newsletter A.")
        case 4:
            email = input("Enter email to remove from Newsletter B: ")
            if email in newsletter_B:
                newsletter_B.remove(email)
                print("Subscriber removed from Newsletter B.")
            else:
                print("Email not found in Newsletter B.")
        case 5:
            print("\nNewsletter A Subscribers:", newsletter_A)
            print("Total in A:", len(newsletter_A))
            print("\nNewsletter B Subscribers:", newsletter_B)
            print("Total in B:", len(newsletter_B))
        case 6:
            common = newsletter_A.intersection(newsletter_B)
            print("Subscribed to both A and B:", common)
        case 7:
            print("Exiting program.")
            break
        case _:
            print("Invalid choice. Try again.")
