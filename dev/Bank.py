# Bank Account Management with Auto Account Number and PIN

accounts = {}
next_account = 100000   

while True:
    print("\n--- Bank Menu ---")
    print("1. Create account")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Check balance")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            balance = float(input("Enter initial balance: "))
            pin = input("Set a 4-digit PIN: ")

            acc_no = str(next_account)
            accounts[acc_no] = {
                "balance": balance,
                "pin": pin
            }

            print("Account created successfully.")
            print("Your account number is:", acc_no)

            next_account += 500   

        case 2:
            acc_no = input("Enter account number: ")
            if acc_no in accounts:
                amount = float(input("Enter amount to deposit: "))
                accounts[acc_no]["balance"] += amount
                print("Deposit successful.")
                print("New balance:", accounts[acc_no]["balance"])
            else:
                print("Account not found.")
        case 3:
            acc_no = input("Enter account number: ")
            if acc_no in accounts:
                entered_pin = input("Enter PIN: ")
                if entered_pin == accounts[acc_no]["pin"]:
                    amount = float(input("Enter amount to withdraw: "))
                    if accounts[acc_no]["balance"] >= amount:
                        accounts[acc_no]["balance"] -= amount
                        print("Withdrawal successful.")
                        print("Remaining balance:", accounts[acc_no]["balance"])
                    else:
                        print("Insufficient balance.")
                else:
                    print("Incorrect PIN.")
            else:
                print("Account not found.")
        case 4:
            acc_no = input("Enter account number: ")
            if acc_no in accounts:
                entered_pin = input("Enter PIN: ")
                if entered_pin == accounts[acc_no]["pin"]:
                    print("Current balance:", accounts[acc_no]["balance"])
                else:
                    print("Incorrect PIN.")
            else:
                print("Account not found.")
        case 5:
            print("Exiting program.")
            break
        case _:
            print("Invalid choice. Try again.")
