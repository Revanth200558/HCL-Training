print("ATM Withdrawal Process")
N2 = float(input("Enter the Available Balance: "))
N1 = float(input("Enter the Amount you want to withdraw: "))

if N1 > N2:
    print("Insufficient Balance")
else:
    N3 = N2 - N1
    print("Collect Your Cash")
    print("Available Balance:", N3)
print("YOU CAN COLLECT YOUR CARD")