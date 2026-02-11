b = 0
while True:
    print("\nSelect your choice:")
    print("1.Deposit Balance.")
    print("2.Withdraw Balance.")
    print("3.Check Balance.") 
    print("4.Exit.")
    c = int(input("Enter your choice: "))
    match c:
        case 1:
            a = float(input("Enter amount to deposit: "))
            b += a
            print("Amount deposited successfully.")
        case 2:
            a = float(input("Enter amount to withdraw: "))
            if a > b:
                print("Insufficient balance.")
            else:
                b -= a
                print("Amount withdrawn successfully.")
        case 3:
            print("Current balance:", b)
        case 4:
            print("Exiting the program.")
            break

