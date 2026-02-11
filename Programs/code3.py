print("Employee salary comparison")
E1 = float(input("Enter Salary of Employee 1: "))
E2 = float(input("Enter Salary of Employee 2: "))
if (E1 > E2):
    print("Employee 1 has a higher salary:", E1)
elif (E2 > E1):
    print("Employee 2 has a higher salary:", E2)
else:
    print("Both employees have the same salary:", E1)
    